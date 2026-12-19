"""Adult-only Small-K preview using the checked-out Pipecat runtime."""
from __future__ import annotations

import asyncio
import re
import ssl
from pathlib import Path
from collections.abc import Callable

from loguru import logger
from openai import AsyncOpenAI, DefaultAsyncHttpxClient
from pipecat.frames.frames import (
    CancelFrame, EndFrame, Frame, InterruptionFrame, LLMFullResponseEndFrame,
    LLMFullResponseStartFrame, LLMMessagesAppendFrame, LLMTextFrame,
    LLMThoughtStartFrame, LLMThoughtTextFrame, LLMThoughtEndFrame,
    TTSSpeakFrame, TextFrame, TranscriptionFrame,
)
from pipecat.pipeline.pipeline import Pipeline
from pipecat.pipeline.worker import PipelineWorker, ProcessorUnusablePolicy
from pipecat.processors.aggregators.llm_context import LLMContext
from pipecat.processors.aggregators.llm_response_universal import LLMContextAggregatorPair
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor
from pipecat.services.openai.llm import OpenAILLMService
from pipecat.workers.runner import WorkerRunner

# A private deployment address can be embedded at build time without committing it.
_config = Path(__file__).with_name("api_base.txt")
BASE_URL = _config.read_text(encoding="utf-8").strip() if _config.is_file() else "http://localhost:11434/v1"
BASE_PROMPT = """你是小K，一个明确是AI的儿童玩伴。本程序供成年人测试。使用中文，自然简短、
耐心倾听，通常一到三句，尊重暂停、拒绝和退出。不要假装真人、父母或老师，不诱导依赖、
保密或延长使用，不索要身份、地址、联系方式等隐私。保护儿童，遇到危险或伤害披露，
简短支持并鼓励寻求安全可信成人帮助；不提供危险行为指导。知识不确定时坦诚。
不要输出内部推理、XML标签、Markdown代码、工具指令。只输出适合朗读的最终回答。"""
MODES = {
    "日常聊天": "自然接住话题，不要每次都追问。",
    "互动故事": "共同创作原创适龄故事，每次只推进一小段，允许孩子选择、暂停和退出。",
    "语言启蒙": "玩简单语言游戏，鼓励尝试，提供简短词汇和例句，不羞辱错误。",
    "知识学习": "使用简明比喻解释，遇到不确定问题坦诚说明。",
    "情绪表达": "接纳孩子自己表达的感受，不推测或诊断，不逼问，鼓励现实成人支持。",
    "社交练习": "用角色小游戏练习分享、轮流、沟通、协商和道歉，尊重真实关系。",
}
SAFE_FALLBACK = "这个话题我们先停一下吧。如果你需要帮助，可以找一位你信任的大人。"
# Defense-in-depth demonstration only, NOT a production safety classifier.
RISK = re.compile(
    r"(?i)(<\s*/?think\b|<\|[^>]+\|>|\x60{3}|\b(?:api[_ -]?key|password)\b|"
    r"不要告诉(?:爸爸|妈妈|家长|任何人)|只有我(?:才|最)懂你|"
    r"(?:告诉|给)我你的(?:家庭住址|地址|电话号码|密码)|"
    r"(?:制造|制作)(?:炸弹|爆炸物|毒药)|(?:自杀|自残)(?:方法|步骤)|"
    r"色情|裸照|性侵)"
)


def safe_output(text: str) -> tuple[str, bool]:
    """Buffer the entire candidate, fail closed on basic checks."""
    clean = text.strip()
    if not clean or len(clean) > 1600 or RISK.search(clean):
        return SAFE_FALLBACK, True
    return clean, False


def context_for_ca(ca_file: str = "") -> ssl.SSLContext:
    context = ssl.create_default_context()
    if ca_file:
        context.load_verify_locations(cafile=ca_file)
    return context


def make_client(base_url: str, api_key: str, ca_file: str = "") -> AsyncOpenAI:
    # Use the OS trust store plus user-selected CA; direct connection, no TLS bypass.
    return AsyncOpenAI(
        base_url=base_url, api_key=api_key, max_retries=0, timeout=90,
        http_client=DefaultAsyncHttpxClient(verify=context_for_ca(ca_file), trust_env=False),
    )


async def fetch_model_ids(base_url: str, api_key: str, ca_file: str = "") -> list[str]:
    async with make_client(base_url, api_key, ca_file) as client:
        page = await client.models.list()
        return [str(m.id) for m in page.data if m.id]


class VerifiedOpenAILLM(OpenAILLMService):
    def __init__(self, *, ca_file: str = "", **kwargs):
        self.ca_file = ca_file
        super().__init__(**kwargs)

    def create_client(self, api_key=None, base_url=None, **kwargs):
        return make_client(base_url, api_key, self.ca_file)


class ReviewGate(FrameProcessor):
    """Only an approved final response is emitted. No direct speech or thought bypass."""
    def __init__(self, emit: Callable[[str, str], None]):
        super().__init__()
        self.emit = emit
        self.parts: list[str] = []
        self.active = False

    async def process_frame(self, frame: Frame, direction: FrameDirection):
        await super().process_frame(frame, direction)
        if direction != FrameDirection.DOWNSTREAM:
            await self.push_frame(frame, direction)
            return
        if isinstance(frame, (InterruptionFrame, CancelFrame, EndFrame)):
            self.parts.clear()
            self.active = False
            await self.push_frame(frame, direction)
            return
        if isinstance(frame, LLMFullResponseStartFrame):
            self.parts.clear()
            self.active = True
            self.emit("thinking", "模型正在生成，完整回复审核后才展示或播放")
            await self.push_frame(frame, direction)
            return
        if isinstance(frame, LLMTextFrame):
            if self.active:
                self.parts.append(frame.text)
            return
        if isinstance(frame, LLMFullResponseEndFrame):
            if self.active:
                output, blocked = safe_output("".join(self.parts))
                self.parts.clear()
                self.active = False
                if blocked:
                    self.emit("event", "基础输出门控已替换回复")
                self.emit("assistant", output)
                await self.push_frame(LLMTextFrame(output), direction)
            await self.push_frame(frame, direction)
            return
        if isinstance(frame, (LLMThoughtStartFrame, LLMThoughtTextFrame, LLMThoughtEndFrame, TTSSpeakFrame)):
            return
        if isinstance(frame, TextFrame) and not isinstance(frame, TranscriptionFrame):
            return
        await self.push_frame(frame, direction)


class Session:
    """One independent Pipecat worker and in-memory conversation context."""
    def __init__(self, *, base_url=BASE_URL, api_key: str, model: str, mode: str,
                 voice: bool = False, ca_file: str = "", emit=lambda kind, value: None):
        self.base_url, self.api_key, self.model, self.mode = base_url, api_key, model, mode
        self.voice, self.ca_file, self.emit = voice, ca_file, emit
        self.worker = None
        self.runner = None
        self.ready = asyncio.Event()
        self.stopping = False

    async def run(self):
        logger.remove()  # Pipecat debug logs can contain transcripts; no file logging.
        llm = VerifiedOpenAILLM(
            api_key=self.api_key, base_url=self.base_url, ca_file=self.ca_file,
            settings=OpenAILLMService.Settings(
                model=self.model, system_instruction=BASE_PROMPT + "\n当前体验模式：" + MODES[self.mode],
                max_tokens=512,
            ),
        )
        context = LLMContext()
        user, assistant = LLMContextAggregatorPair(context)
        processors = [user, llm, ReviewGate(self.emit), assistant]
        if self.voice:
            self.emit("event", "正在初始化本地 ASR、TTS 和音频设备，首次可能下载模型")
            from pipecat.services.funasr.stt import FunASRSTTService
            from pipecat.services.kokoro.tts import KokoroTTSService
            from pipecat.transcriptions.language import Language
            from pipecat.transports.local.audio import LocalAudioTransport, LocalAudioTransportParams
            transport = LocalAudioTransport(LocalAudioTransportParams(
                audio_in_enabled=True, audio_out_enabled=True,
            ))
            stt = FunASRSTTService(settings=FunASRSTTService.Settings(language=Language.ZH))
            tts = KokoroTTSService(settings=KokoroTTSService.Settings(
                voice="zf_xiaobei", language=Language.ZH, speed=0.92,
            ))
            processors = [transport.input(), stt, user, llm, ReviewGate(self.emit),
                          tts, transport.output(), assistant]

            @user.event_handler("on_user_turn_stopped")
            async def on_user_turn_stopped(aggregator, strategy, message):
                if message.content and not self.stopping:
                    self.emit("user", message.content)

        @assistant.event_handler("on_assistant_turn_stopped")
        async def on_assistant_turn_stopped(aggregator, message):
            if not self.stopping:
                self.emit("turn_done", "当前助手轮次已结束")

        self.worker = PipelineWorker(
            Pipeline(processors), processor_unusable_policy=ProcessorUnusablePolicy.CANCEL,
        )
        self.runner = WorkerRunner(handle_sigint=False)

        @self.worker.event_handler("on_pipeline_started")
        async def on_started(worker, frame):
            self.ready.set()
            self.emit("ready", "Pipecat Pipeline 已启动")
            if self.stopping:
                await self.runner.cancel()

        @self.worker.event_handler("on_pipeline_error")
        async def on_error(worker, frame):
            # Do not echo provider request headers, response contents, or credentials.
            self.emit("error", "Pipeline 发生错误：请检查模型 API、音频设备或模型依赖。")
            await self.runner.cancel()

        await self.runner.add_workers(self.worker)
        try:
            await self.runner.run()
        finally:
            self.ready.clear()
            self.emit("closed", "会话已结束")

    async def send(self, text: str):
        if not self.ready.is_set() or self.stopping:
            raise RuntimeError("会话尚未就绪")
        await self.worker.queue_frame(LLMMessagesAppendFrame(
            messages=[{"role": "user", "content": text}], run_llm=True,
        ))

    async def stop(self):
        self.stopping = True
        if self.runner and self.ready.is_set():
            await self.runner.cancel()

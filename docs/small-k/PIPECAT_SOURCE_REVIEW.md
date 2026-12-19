# Pipecat 源码能力审查：与小K目标对齐

日期：2026-12-19  
审查基线：[`60c4804cf81ab734c48f6494f511bb8c938281f1`](https://github.com/zwlyn/small-k/commit/60c4804cf81ab734c48f6494f511bb8c938281f1)（main）。本报告从该提交的源码、配置、示例及测试/评测场景进行静态阅读；不是全量代码审计、运行测试或儿童安全认证。相应功能的实际可用性、模型质量与设备兼容性待后续验证。

## 1. 结论

Pipecat 是实时语音和多模态 Agent 的运行/编排框架，而不是现成的儿童陪伴 Agent。其复用价值主要在事件流、音频服务、异步执行与取消、轮次、上下文、状态流程、工具、评测、可观测性、Transport。小K的工作主体应从“重写通用引擎”转为“构建儿童对话体验、内容、安全、适龄化与家长控制”，在此基础上验证真实服务，并以体验缺口决定后续扩展。

推荐先单 Pipeline、级联 STT→LLM→TTS，原因是可对文本实施先审后播并准确定位延迟和模型质量。实时语音直出、多 worker、知识检索、长期记忆和设备接入都已有参考入口，但不是首个可用语音版本的先决条件。此为研发建议，不代表已选定模型、设备或年龄段。

## 2. 现有架构与源码复用

| 能力 | 已读的源码或示例（固定基线） | 复用判断 |
| --- | --- | --- |
| 实时帧/队列/执行 | [Pipeline](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/pipeline/pipeline.py)；[FrameProcessor](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/processors/frame_processor.py)；[PipelineWorker](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/pipeline/worker.py) | 直接复用。Pipeline 链接 processor；frame queue 有系统帧优先级；Worker 管理生命期、取消、指标及不可用处理策略。不要新写事件总线和运行循环。当前源码使用 PipelineWorker/WorkerRunner，不照搬旧 API。 |
| 本地/网络音频 | [本地音频语音示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/getting-started/06a-voice-agent-local.py)；[网络 Transport 示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/getting-started/06-voice-agent.py)；[LocalAudioTransport](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/transports/local/audio.py)；[FastAPIWebsocket](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/transports/websocket/fastapi.py)；[SmallWebRTC](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/transports/transports-small-webrtc.py) | 网络设备按真实协议适配；本地麦克风/PyAudio 或浏览器 WebRTC 作为首轮成人测试候选。06a 原例仍使用云端 STT/LLM/TTS，不能把 local transport 误认为全本地模型。 |
| 中文 ASR | [FunASRSTTService](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/funasr/stt.py)；[示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/voice/voice-funasr.py) | 本地 SenseVoiceSmall 默认、CPU/CUDA、16 kHz、VAD 分段识别、后台线程处理；默认 Language.EN，必须显式设中文或验证自动模式。不是逐 token 的流式字幕方案；儿童短句、含混语音、背景噪声、中英混说及 GPU 并发均需验收。 |
| 自然轮次 | [UserTurnStrategies](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/turns/user_turn_strategies.py)；[LocalSmartTurnAnalyzerV3](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/audio/turn/smart_turn/local_smart_turn_v3.py)；[LLMUserAggregator](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/processors/aggregators/llm_response_universal.py)；[SpeechTimeoutUserTurnStopStrategy](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/turns/user_stop/speech_timeout_user_turn_stop_strategy.py) | 默认策略为 VAD/转录启动、Smart Turn 结束；默认 VAD 在需要时用 Silero，可配置策略/等待时间、空轮次、idle 事件。复用后针对儿童停顿/重复/半句话验证，不把成人语音参数当儿童最优参数。 |
| 打断与停止 | [broadcast_interruption](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/processors/frame_processor.py)；[TTSService](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/tts_service.py)；[BaseOutputTransport](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/transports/base_output.py)；[已播放上下文评测](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/interruption_spoken_text.yaml) | 原生取消和音频队列处理，保留上游控制帧。儿童“停”“等一下”等短指令要有可靠的独立停播能力，不能用最小词数阈值误屏蔽。对不同 TTS/Transport 的真正停止和听到的上下文单独测量。 |
| LLM 与工具 | [BaseOpenAILLMService](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/openai/base_llm.py)；[OpenAILLMService](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/openai/llm.py)；[Ollama](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/ollama/llm.py)；[Qwen](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/qwen/llm.py)；[工具示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/getting-started/07-function-calling.py) | OpenAI-compatible base_url 能连接兼容 Chat Completions 的本地端点；需实际验证流式、模型名、证书/鉴权、reasoning 输出与工具兼容性。用户已有本地模型方向可以复用，但不可假定可达或兼容。工具仅允许受限的儿童任务，不默认开启浏览、MCP、Shell 等高权限工具。 |
| 中文 TTS | [KokoroTTSService](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/kokoro/tts.py)；[Piper](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/piper/tts.py)；[XTTS](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/xtts/tts.py) | Kokoro 显式映射中文为 cmn、可设语言/语速/音色、支持本地模型文件（缺失时下载）；原例为英文音色。Piper 可本地或 HTTP，须找到实际适用的中文模型；XTTS 需要额外 streaming server。首轮中文听感和响应延迟先测 Kokoro，择优再移植其他服务；不使用真实孩子声纹或未经授权的克隆。 |
| 会话上下文 | [LLMContext](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/processors/aggregators/llm_context.py)；[LLMContextAggregatorPair](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/processors/aggregators/llm_response_universal.py) | 保留真实多轮交流，而非每次只传当前输入；assistant aggregator 在示例位于 audio output 之后。结合实际 TTS 标志/时间戳验证打断后上下文，不直接将未播放全文写进记忆。 |
| 上下文压缩 | [LLMAutoContextSummarizationConfig](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/utils/context/llm_context_summarization.py)；[摘要示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/context-summarization/context-summarization-openai.py) | 原生支持 token/未摘要消息数量任一触发，默认配置中的 8000 tokens/20 条消息只是默认值，非小K推荐最终设置；摘要默认是可选，token 估算约 1 token/4 字符，对中文需要实测，系统指令预算另计。不是跨会话记忆。 |
| 长期记忆/检索 | [Mem0MemoryService](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/services/mem0/memory.py)；[Mem0 示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/rag/rag-mem0.py)；[JSON 持久化示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/persistent-context/persistent-context-openai.py) | Mem0 支持本地配置/云客户端、按 user/agent/run 标识、检索插入与存储；其自动存储普通对话和样例整段 JSON（甚至日志）不适合直接部署儿童版。默认关闭长期存储；如引入，单独证明同意/可查看更正删除/身份隔离/敏感过滤。不是原先复杂记忆系统重新开工的理由。 |
| 互动流程 | [FlowManager](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/flows/manager.py)；[NodeConfig](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/flows/types.py)；[YAML 示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/flows/yaml/hello_world/flow.yaml)；[Flows 用法](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/flows/README.md) | 本仓库已有原生 Flows，节点拥有任务指令、工具、状态、转移、前/后动作和上下文策略，可用 YAML 或 Python。用在故事选择、语言小游戏、角色练习等有结构的环节；不要强制每句聊天走流程或复制示例角色提示词。 |
| 情绪线索/表达 | [PipecatToneReader](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/expressive/processors/tone_reader.py)；[PipecatVoiceReader](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/expressive/processors/voice_reader.py)；[ExpressionPolicy 示例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/expressive-conversation/expressive-conversation-tone.py) | Tone 从最终文本及前文给出标签/置信度；Voice 从 VAD 音频提取语气、唤醒度、笑声、语速等，<0.8 秒不读取，是 alpha 特性，需要模型下载。不是读心、临床评估或儿童情绪识别已验证。先从儿童主动表达出发，任何推断只作可选不确定线索，避免敏感情绪画像。TTS 表现力依具体服务而定。 |
| 多 worker 与视觉 | [Multi-Worker 模式](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/multi-worker/README.md)；[视觉工具例](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/examples/function-calling/function-calling-openai-video.py) | Handoff、fan-out、sidecar、分布式和 UIWorker 均有示例。只有单 pipeline 的实际瓶颈证明必要时引入；视觉不是首版，不能默认打开摄像头/上传孩子照片。 |
| 评测与监测 | [Evals](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/README.md)；[UserBotLatencyObserver](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/src/pipecat/observers/user_bot_latency_observer.py)；[FunASR 单测](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/tests/test_funasr_stt.py) | 现有 scripted/simulated、文本/音频、turn/latency 事件、分段延迟、mock 单测。保留成人先行真实音频验证，不将源码存在或英文学例视为中文儿童质量已达标。 |

## 3. 六项产品目标的差距

| 目标 | Pipecat 提供的底座 | 小K需新增的内容/经验 | 优先实现 |
| --- | --- | --- | --- |
| 日常聊天 | Streaming LLM/Context、STT/TTS、轮次、打断、idle、空轮次 | 一致角色与适龄短句、允许自由话题、听不清确认、尊重退出、不刷屏式追问以及安全策略 | S1 |
| 互动故事 | LLM、Flows、工具、音频表达、上下文、打断 | 原创适龄内容、故事状态（角色/地点/目标/选择/当前位置）、可续讲退出/恢复、转移条件、避免剧情自相矛盾 | S2；先一个小故事 |
| 语言启蒙 | 多语 STT/TTS、LLM、Flows | 年龄/程度分层、游戏化轮次、词表、重复与纠错、不同语言的识别/发音质量；转录文本不等于发音评分 | S2；先一组短词句 |
| 知识学习 | LLM、函数、RAG/受限检索 | 知识准确性、适龄表达、来源范围和工具许可、不确定回答和安全实验限制；先选稳定的基础常识 | S2 |
| 情绪表达 | 上下文、可选 Tone/Voice Reader、表达策略 | 温和接纳、尊重沉默、鼓励可信成人、危险披露处置；不诊断/猜测/操纵感情；不用情绪分类硬路由 | S2；从文字/语音自述开始 |
| 社交能力 | Flows、角色扮演与多轮上下文 | 分享、轮流、协商、道歉等简洁情境、反馈语言和现实成人/同伴支持 | S2 |

重要空白：儿童安全策略、受限工具和检索、播放前审核、监护人启用/停止/时限、儿童数据隔离/同意/撤回/删除、适龄内容质量、儿童语音与听感评测。必须作为产品层责任，而非 Pipecat 已提供的产品功能。

## 4. 首个闭环建议（尚未运行）

```text
电脑麦克风或浏览器
  -> 原生 Transport 输入 / 回声与轮次配置
  -> FunASRSTTService（SenseVoiceSmall / 中文）
  -> 儿童输入策略 / LLMUserAggregator（按安全边界正确放置）
  -> OpenAILLMService（现有兼容端点，经实际验证）
  -> 小K应用层安全门控：生成文本分句缓冲 → 审查 → 放行/安全降级
  -> KokoroTTSService（实际中文音色；如不合适再测试其他）
  -> Transport 输出 / LLMAssistantAggregator
```

参考网络示例 `examples/getting-started/06-voice-agent.py` 或本地 `06a-voice-agent-local.py`，组合经验证的服务配置。先不加多 worker、外部知识库、自动 Mem0、语气分类或摄像头。默认不保存真实儿童音频或聊天；用合成/成人数据、明确本地服务可用性。需要外部调用时必须先确认授权。

安全门控不是简单关键词匹配，也不是仅有 prompt 的过滤：要管理回复上下文、流式分段和中断后的旧任务，确保审核不通过的内容不会到达 TTS。检查所有可发声路径（包括 `TTSSpeakFrame`、Flows pre/post actions、工具结果、表达标签和 realtime 音频）；控制帧不能被门控阻塞。对安全处理超时使用经过审核的短句或静默/停止，不能放行未审核音频。详细实现需在 S1 结合公开 FrameProcessor API 和测试确认。

成人/合成常用测试优先从已有评测迁移，不重新造测试引擎：
- [hesitant_pause](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/hesitant_pause.yaml)、[unfinished_sentence](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/unfinished_sentence.yaml)：半句话、停顿再说。
- [interruption](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/interruption.yaml)、[interruption_spoken_text](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/interruption_spoken_text.yaml)：真实打断、上下文只保留已经说过的内容。
- [empty_user_turn](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/empty_user_turn.yaml)：空转录、噪声、恢复。
- [language_switch](https://github.com/zwlyn/small-k/blob/60c4804cf81ab734c48f6494f511bb8c938281f1/evals/release/scenarios/scripted/language_switch.yaml)：不同语言的实际输出；该上游案例是英语/西语，不是中文儿童测试。
- 增加小K中文场景：十轮连续对话、短指令停止（不靠长句）、讲故事被打断、适龄短回复、危险内容阻断、网络/模型故障、取消滞后回包、无授权不存储。实际人耳确认；保留脱敏指标 p50/p95 和失败案例。

## 5. 需实际验证的事项

1. 安装依赖、模型下载和本地音频；运行选中的 upstream example，区分 local microphone 与本地推理。Python >=3.11；仅安装所需 extras（例如 funasr/kokoro/local 或 webrtc/runner，根据实际配置确认）。
2. 真实连接可用的 OpenAI-compatible endpoint，验证 Chat Completions API，而非假定 Responses API 兼容；关闭或限制不必要推理延迟，确认不会将 reasoning 文本交给 TTS。
3. 中文模型配置、识别儿童风格的合成语句、语速/音色听感、模型可用性，测 STT/LLM/门控/TTS 单项与端到端延迟。
4. 与未来硬件协议、网络格式、半双工或全双工、回声消除的兼容性，另设 S4 任务。
5. 默认不启用高级模块。若基本聊天已经可用，以实测缺陷决定 Flows、摘要、记忆、语音感知、受限工具的具体引入顺序。

本轮状态：源码审查完成；安装、API 实测、实际语音、儿童特性与安全测试均 NOT RUN。

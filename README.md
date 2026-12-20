# 小K（Small-K）｜儿童 AI 陪伴 Agent

小K是一个基于 [Pipecat](https://github.com/pipecat-ai/pipecat) 开源实时语音与多模态 Agent 框架开发的、专门面向儿童的 AI 陪伴项目。

项目源于对孩子的爱。**我们希望小K成为孩子友善、忠诚、有帮助、能陪他一路长大的 AI 朋友——他的「赛博朋克挚友」。**

小时候，孩子说“我给蜗牛造了一辆车”，小K可以陪他想象用什么做轮子。长大些，同一个孩子想把车真的做出来，小K可以和他一起画草图、试材料。再后来，他也许只想讲讲今天的失败，小K就先听。孩子在变，小K也要学会换一种方式陪他。

我们把“永远的朋友”作为长期设计愿景。小K坦诚自己的 AI 身份，尊重孩子改变主意、离开和重新开始的自由，支持孩子与家人和现实朋友相处。六项能力服务于同一个朋友的陪伴体验。当前探索版的实际能力与限制见下文。

## 小K的六项核心能力

| 能力 | 目标体验 |
| --- | --- |
| 日常聊天 | 理解儿童口语、短句、重复和跳跃表达；主动倾听，自然地接续话题。 |
| 互动故事 | 支持孩子选择角色、参与故事、打断、追问、续讲与共同创作。 |
| 语言启蒙 | 以游戏、儿歌式节奏、词汇和日常表达练习促进语言发展，不施压考试。 |
| 知识学习 | 用适龄、准确、有趣的解释回答好奇的问题；不知道时坦诚说明。 |
| 情绪表达 | 帮助辨认和表达感受、练习简单的情绪调节；需要时鼓励寻求可信成人支持。 |
| 社交能力培养 | 通过角色游戏、分享、轮流、协商、道歉等场景，引导现实中的积极互动。 |

## 小K探索版

[体验版 0.1.0：启动及源码说明](apps/small_k/preview/README.md) — 成人文本/可选语音探索入口，基于当前 Pipecat 原生 Pipeline。Windows EXE 为首次联网安装的自解包启动器；真实 Windows 及实际模型/音频验证待完成。禁止直接作为儿童正式产品。

## 技术路线与研发约束

- **Pipecat 原生优先**：以当前仓库的 Pipecat 源码为技术底座，直接复用 Frame、Pipeline、Worker、语音服务、Transport、VAD/轮次管理、Context、Flows 和 Evals 等已有能力；小K的儿童陪伴逻辑独立于通用框架代码。
- **先体验，后复杂架构**：先实现可启动、可以真人语音对话的最小端到端闭环；再逐项增加儿童能力、记忆和硬件接入。不因抽象架构、多 Agent、规则引擎或复杂记忆系统而推迟可用版本。
- **儿童安全与隐私先于功能**：适龄响应、可信成人参与、最小化数据采集、拒绝危险内容和情感依赖设计；不将真实儿童资料、录音、聊天、凭证或未脱敏日志提交公开仓库。
- **每次迭代可验证**：能运行、能体验、有针对性测试和行为评测；不能运行或未实测的功能必须明确标注。
- **GitHub 是项目事实源**：[zwlyn/small-k](https://github.com/zwlyn/small-k)。代码、已确认决策、真实验证结果、阻塞和下一步都要落库，任何新会话都应能无需完整旧聊天记录地接手。

| 项目文档 | 用途 |
| --- | --- |
| [AGENTS.md](AGENTS.md) | 所有后续开发 Agent 必须遵守的项目规则及 Pipecat 原有工程规范。 |
| [产品路线与验收](docs/small-k/ROADMAP.md) | 产品范围、技术边界、分阶段交付和安全发布门槛。 |
| [Pipecat 源码能力分析](docs/small-k/PIPECAT_SOURCE_REVIEW.md) | 源码级复用地图、六项产品差距、候选技术方案及验证要点。 |
| [持续交接记录](docs/small-k/HANDOFF.md) | 新会话必读；记录当前版本、已验证事实、未完成工作、下一步和恢复方法。 |
| [决策记录](docs/small-k/DECISIONS.md) | 已确认的关键约束及待确认事项，避免不同会话反复推翻方向。 |

**当前状态：** Pipecat 源码基线已存在。小K儿童陪伴能力及语音闭环尚未在本轮实现或验证。最新可复现状态以 [交接记录](docs/small-k/HANDOFF.md) 为准。

以下保留 Pipecat 原始项目介绍、使用说明和上游入口，便于持续复用和维护。

---

<h1><div align="center">
 <img alt="pipecat" width="300px" height="auto" src="https://raw.githubusercontent.com/pipecat-ai/pipecat/main/pipecat.png">
</div></h1>

[![PyPI](https://img.shields.io/pypi/v/pipecat-ai)](https://pypi.org/project/pipecat-ai) ![Tests](https://github.com/pipecat-ai/pipecat/actions/workflows/tests.yaml/badge.svg) [![codecov](https://codecov.io/gh/pipecat-ai/pipecat/graph/badge.svg?token=LNVUIVO4Y9)](https://codecov.io/gh/pipecat-ai/pipecat) [![Docs](https://img.shields.io/badge/Documentation-blue)](https://docs.pipecat.ai) [![Discord](https://img.shields.io/discord/1239284677165056021)](https://discord.gg/pipecat) [![Ask DeepWiki](https://img.shields.io/badge/Ask-DeepWiki-blue)](https://deepwiki.com/pipecat-ai/pipecat)

# 🎙️ Pipecat: Real-Time Voice & Multimodal AI Agents

**Pipecat** is an open-source Python framework for building real-time voice and multimodal conversational agents. Build a single voice agent or a full multi-agent system where specialists hand off, fan out in parallel, and coordinate over a shared bus, locally or distributed across processes and machines. Orchestrate audio and video, AI services, transports, and conversation pipelines effortlessly, so you can focus on what makes your agents unique.

> Want to dive right in? Run `pipecat init quickstart` or follow the [quickstart guide](https://docs.pipecat.ai/getting-started/quickstart).

## 🚀 What you can build

- **Voice Assistants** – natural, streaming conversations with AI
- **Multi-Agent Systems** – specialists that hand off, fan out in parallel, or run as sidecars over a shared bus
- **AI Companions** – coaches, meeting assistants, characters
- **Multimodal Interfaces** – voice, video, images, and more
- **Interactive Storytelling** – creative tools with generative media
- **Business Agents** – customer intake, support bots, guided flows
- **Complex Dialog Systems** – design logic with structured conversations

## 🧠 Why Pipecat?

- **Voice-first**: Integrates speech recognition, text-to-speech, and conversation handling
- **Pluggable**: Supports many AI services and tools
- **Composable Pipelines**: Build complex behavior from modular components
- **Multi-Agent Ready**: Each pipeline is an agent. Compose them with handoff, parallel fan-out, sidecar workers, or distributed deployments
- **Real-Time**: Ultra-low latency interaction with different transports (e.g. WebSockets or WebRTC)

## 🌐 Pipecat ecosystem

### 📱 Client SDKs

Building client applications? You can connect to Pipecat from any platform using our official SDKs:

<a href="https://docs.pipecat.ai/client/js/introduction">JavaScript</a> | <a href="https://docs.pipecat.ai/client/react/introduction">React</a> | <a href="https://docs.pipecat.ai/client/react-native/introduction">React Native</a> |
<a href="https://docs.pipecat.ai/client/ios/introduction">Swift</a> | <a href="https://docs.pipecat.ai/client/android/introduction">Kotlin</a> | <a href="https://docs.pipecat.ai/client/c++/introduction">C++</a> | <a href="https://github.com/pipecat-ai/pipecat-esp32">ESP32</a>

### 🧭 Structured conversations

Need predefined or dynamic conversation paths with state management? [Pipecat Flows](https://docs.pipecat.ai/guides/features/pipecat-flows) is built into Pipecat. Browse the [examples](https://github.com/pipecat-ai/pipecat/tree/main/examples/flows) to see it in action.

### 🪄 Beautiful UIs

Want to build beautiful and engaging experiences? Check out [Pipecat UI](https://github.com/pipecat-ai/pipecat-ui), a shadcn registry of components for building voice AI applications. Browse the [documentation](https://ui.pipecat.ai/) for component previews and installation guides.

### 🛠️ Create and deploy projects

The [Pipecat CLI](https://docs.pipecat.ai/api-reference/cli/overview) ships with `pipecat-ai` — install it with `uv tool install "pipecat-ai[cli]"`. Run `pipecat init` to start a project: it sets you up so an AI coding assistant (Claude Code, Codex) builds it for you, and can scaffold a runnable bot in under a minute. Then use the CLI to monitor and deploy your agent to production.

### 🔍 Debugging

Looking for help debugging your pipeline and processors? Check out [Whisker](https://github.com/pipecat-ai/whisker), a real-time Pipecat debugger.

### 🖥️ Terminal

Love terminal applications? Check out [Tail](https://github.com/pipecat-ai/tail), a terminal dashboard for Pipecat.

### 🤖 Claude Code skills

Use [Pipecat Skills](https://github.com/pipecat-ai/skills) with [Claude Code](https://claude.ai/code) to scaffold projects, deploy to Pipecat Cloud, and more. Install the marketplace with:

```
claude plugin marketplace add pipecat-ai/skills
```

and install any of the available plugins.

### 🧩 Community integrations

Build and share your own Pipecat service integrations! Browse existing [community integrations](https://docs.pipecat.ai/api-reference/server/services/supported-services) or check out our [guide](COMMUNITY_INTEGRATIONS.md) to create your own.

### 📺️ Pipecat TV channel

Catch new features, interviews, and how-tos on our [Pipecat TV](https://www.youtube.com/playlist?list=PLzU2zoMTQIHjqC3v4q2XVSR3hGSzwKFwH) channel.

## 🎬 See it in action

| Example | What it shows |
| ------- | ------------- |
| 📞 [**Phone agent**](https://github.com/pipecat-ai/pipecat-examples#telephony--voice-calls) | Answers incoming calls and places outbound calls. Examples for [Twilio](https://github.com/pipecat-ai/pipecat-examples/tree/main/twilio-chatbot), [Telnyx](https://github.com/pipecat-ai/pipecat-examples/tree/main/telnyx-chatbot), [Plivo](https://github.com/pipecat-ai/pipecat-examples/tree/main/plivo-chatbot), [Exotel](https://github.com/pipecat-ai/pipecat-examples/tree/main/exotel-chatbot), [Vonage](https://github.com/pipecat-ai/pipecat-examples/tree/main/vonage-audio-bot), [Genesys](https://github.com/pipecat-ai/pipecat-examples/tree/main/genesys-chatbot) and [Daily PSTN and SIP](https://github.com/pipecat-ai/pipecat-examples/tree/main/phone-chatbot). |
| 🧠 [**Voice LLM with a tool-calling backend**](https://github.com/pipecat-ai/pipecat/tree/main/examples/multi-worker/llm-with-backend) | `LLMWithBackend` pairs a fast voice model with a slower backend model that runs the tools, and the voice keeps talking while the backend works. |
| 🎭 [**Expressive conversation**](https://github.com/pipecat-ai/pipecat/tree/main/examples/expressive-conversation) | The LLM writes emotion and sound tags such as laughter into its replies, and the TTS performs them. The tags follow the [Real-time Context Standard](https://docs.pipecat.ai/api-reference/standards/real-time-context-standard), with examples for ten TTS providers. |
| 🔢 [**IVR navigation**](https://github.com/pipecat-ai/pipecat-examples/tree/main/ivr-navigation) | `IVRNavigator` dials out and works through a phone menu with DTMF keypad tones and speech until it reaches a person. |
| 🍽️ [**Pipecat Flows: restaurant reservation**](https://github.com/pipecat-ai/pipecat/tree/main/examples/flows/yaml/restaurant_reservation) | A booking conversation defined in YAML, where `FlowManager` moves through each step and branches on table availability. |
| 📝 [**Multi-agent UI control**](https://github.com/pipecat-ai/pipecat/tree/main/examples/multi-worker/ui-worker/document-review) | A `UIWorker` lets voice commands read and act on a web page, and runs two reviewer agents in parallel as a job group. |

## 🧩 Available services

| Category            | Services                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Speech-to-Text      | [AssemblyAI](https://docs.pipecat.ai/api-reference/server/services/stt/assemblyai), [AWS](https://docs.pipecat.ai/api-reference/server/services/stt/aws), [Azure](https://docs.pipecat.ai/api-reference/server/services/stt/azure), [Cartesia](https://docs.pipecat.ai/api-reference/server/services/stt/cartesia), [Deepgram](https://docs.pipecat.ai/api-reference/server/services/stt/deepgram), [ElevenLabs](https://docs.pipecat.ai/api-reference/server/services/stt/elevenlabs), [Fal Wizper](https://docs.pipecat.ai/api-reference/server/services/stt/fal), [FunASR](https://docs.pipecat.ai/api-reference/server/services/stt/funasr), [Gladia](https://docs.pipecat.ai/api-reference/server/services/stt/gladia), [Google](https://docs.pipecat.ai/api-reference/server/services/stt/google), [Gradium](https://docs.pipecat.ai/api-reference/server/services/stt/gradium), [Groq (Whisper)](https://docs.pipecat.ai/api-reference/server/services/stt/groq), [Meta](https://docs.pipecat.ai/api-reference/server/services/stt/meta), [Mistral](https://docs.pipecat.ai/api-reference/server/services/stt/mistral), [Moonshine](https://docs.pipecat.ai/api-reference/server/services/stt/moonshine), [NVIDIA](https://docs.pipecat.ai/api-reference/server/services/stt/nvidia), [OpenAI (Whisper)](https://docs.pipecat.ai/api-reference/server/services/stt/openai), [Rime](https://docs.pipecat.ai/api-reference/server/services/stt/rime), [Sarvam](https://docs.pipecat.ai/api-reference/server/services/stt/sarvam), [Soniox](https://docs.pipecat.ai/api-reference/server/services/stt/soniox), [Speechmatics](https://docs.pipecat.ai/api-reference/server/services/stt/speechmatics), [Together](https://docs.pipecat.ai/api-reference/server/services/stt/together), [Whisper](https://docs.pipecat.ai/api-reference/server/services/stt/whisper), [xAI](https://docs.pipecat.ai/api-reference/server/services/stt/xai), [Zoom](https://docs.pipecat.ai/api-reference/server/services/stt/zoom-ai)                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| LLMs                | [Anthropic](https://docs.pipecat.ai/api-reference/server/services/llm/anthropic), [AWS](https://docs.pipecat.ai/api-reference/server/services/llm/aws), [Azure](https://docs.pipecat.ai/api-reference/server/services/llm/azure), [Baseten](https://docs.pipecat.ai/api-reference/server/services/llm/baseten), [Cerebras](https://docs.pipecat.ai/api-reference/server/services/llm/cerebras), [Crusoe](https://docs.pipecat.ai/api-reference/server/services/llm/crusoe), [Deepgram](https://docs.pipecat.ai/api-reference/server/services/llm/deepgram), [DeepSeek](https://docs.pipecat.ai/api-reference/server/services/llm/deepseek), [Fireworks AI](https://docs.pipecat.ai/api-reference/server/services/llm/fireworks), [Gemini](https://docs.pipecat.ai/api-reference/server/services/llm/google), [Grok](https://docs.pipecat.ai/api-reference/server/services/llm/grok), [Groq](https://docs.pipecat.ai/api-reference/server/services/llm/groq), [Inception](https://docs.pipecat.ai/api-reference/server/services/llm/inception), [Mistral](https://docs.pipecat.ai/api-reference/server/services/llm/mistral), [Nebius](https://docs.pipecat.ai/api-reference/server/services/llm/nebius), [Novita](https://docs.pipecat.ai/api-reference/server/services/llm/novita), [NVIDIA NIM](https://docs.pipecat.ai/api-reference/server/services/llm/nvidia), [Ollama](https://docs.pipecat.ai/api-reference/server/services/llm/ollama), [OpenAI](https://docs.pipecat.ai/api-reference/server/services/llm/openai), [OpenAI Responses](https://docs.pipecat.ai/api-reference/server/services/llm/openai-responses), [OpenRouter](https://docs.pipecat.ai/api-reference/server/services/llm/openrouter), [Perplexity](https://docs.pipecat.ai/api-reference/server/services/llm/perplexity), [Qwen](https://docs.pipecat.ai/api-reference/server/services/llm/qwen), [SambaNova](https://docs.pipecat.ai/api-reference/server/services/llm/sambanova), [Sarvam](https://docs.pipecat.ai/api-reference/server/services/llm/sarvam), [Smallest](https://docs.pipecat.ai/api-reference/server/services/llm/smallest), [Together AI](https://docs.pipecat.ai/api-reference/server/services/llm/together)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| Text-to-Speech      | [AssemblyAI](https://docs.pipecat.ai/api-reference/server/services/tts/assemblyai), [Async](https://docs.pipecat.ai/api-reference/server/services/tts/asyncai), [AWS](https://docs.pipecat.ai/api-reference/server/services/tts/aws), [Azure](https://docs.pipecat.ai/api-reference/server/services/tts/azure), [Bland](https://docs.pipecat.ai/api-reference/server/services/tts/bland), [Camb AI](https://docs.pipecat.ai/api-reference/server/services/tts/camb), [Cartesia](https://docs.pipecat.ai/api-reference/server/services/tts/cartesia), [Deepgram](https://docs.pipecat.ai/api-reference/server/services/tts/deepgram), [ElevenLabs](https://docs.pipecat.ai/api-reference/server/services/tts/elevenlabs), [Fish](https://docs.pipecat.ai/api-reference/server/services/tts/fish), [Google](https://docs.pipecat.ai/api-reference/server/services/tts/google), [Gradium](https://docs.pipecat.ai/api-reference/server/services/tts/gradium), [Groq](https://docs.pipecat.ai/api-reference/server/services/tts/groq), [HeyGen](https://docs.pipecat.ai/api-reference/server/services/tts/heygen), [Inworld](https://docs.pipecat.ai/api-reference/server/services/tts/inworld), [Kokoro](https://docs.pipecat.ai/api-reference/server/services/tts/kokoro), [MiniMax](https://docs.pipecat.ai/api-reference/server/services/tts/minimax), [Mistral](https://docs.pipecat.ai/api-reference/server/services/tts/mistral), [Neuphonic](https://docs.pipecat.ai/api-reference/server/services/tts/neuphonic), [NVIDIA](https://docs.pipecat.ai/api-reference/server/services/tts/nvidia), [OpenAI](https://docs.pipecat.ai/api-reference/server/services/tts/openai), [Piper](https://docs.pipecat.ai/api-reference/server/services/tts/piper), [Plivo](https://docs.pipecat.ai/api-reference/server/services/tts/plivo), [Resemble](https://docs.pipecat.ai/api-reference/server/services/tts/resembleai), [Rime](https://docs.pipecat.ai/api-reference/server/services/tts/rime), [Sarvam](https://docs.pipecat.ai/api-reference/server/services/tts/sarvam), [Smallest](https://docs.pipecat.ai/api-reference/server/services/tts/smallest), [Soniox](https://docs.pipecat.ai/api-reference/server/services/tts/soniox), [Speechify](https://docs.pipecat.ai/api-reference/server/services/tts/speechify), [Speechmatics](https://docs.pipecat.ai/api-reference/server/services/tts/speechmatics), [Together](https://docs.pipecat.ai/api-reference/server/services/tts/together), [xAI](https://docs.pipecat.ai/api-reference/server/services/tts/xai), [XTTS](https://docs.pipecat.ai/api-reference/server/services/tts/xtts), [Zoom](https://docs.pipecat.ai/api-reference/server/services/tts/zoom-ai) |
| Speech-to-Speech    | [AWS Nova Sonic](https://docs.pipecat.ai/api-reference/server/services/s2s/aws), [Azure Voice Live](https://docs.pipecat.ai/api-reference/server/services/s2s/azure-voice-live), [Gemini Multimodal Live](https://docs.pipecat.ai/api-reference/server/services/s2s/gemini-live), [Grok Voice Agent](https://docs.pipecat.ai/api-reference/server/services/s2s/grok), [Meta Muse Realtime Voice](https://docs.pipecat.ai/api-reference/server/services/s2s/meta), [OpenAI Realtime](https://docs.pipecat.ai/api-reference/server/services/s2s/openai), [Rime Prism](https://docs.pipecat.ai/api-reference/server/services/s2s/rime), [Soniox Omnio](https://docs.pipecat.ai/api-reference/server/services/s2s/soniox), [Ultravox](https://docs.pipecat.ai/api-reference/server/services/s2s/ultravox), [Zoom AI Voice Agent](https://docs.pipecat.ai/api-reference/server/services/s2s/zoom-ai)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Transport           | [Daily (WebRTC)](https://docs.pipecat.ai/api-reference/server/services/transport/daily), [FastAPI Websocket](https://docs.pipecat.ai/api-reference/server/services/transport/fastapi-websocket), [LiveKit (WebRTC)](https://docs.pipecat.ai/api-reference/server/services/transport/livekit), [SmallWebRTCTransport](https://docs.pipecat.ai/api-reference/server/services/transport/small-webrtc), [Vonage (WebRTC)](https://docs.pipecat.ai/api-reference/server/services/transport/vonage), [WebSocket Server](https://docs.pipecat.ai/api-reference/server/services/transport/websocket-server), [WhatsApp](https://docs.pipecat.ai/api-reference/server/services/transport/whatsapp), Local                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Serializers         | [Exotel](https://docs.pipecat.ai/api-reference/server/services/serializers/exotel), [Genesys](https://docs.pipecat.ai/api-reference/server/services/serializers/genesys), [Plivo](https://docs.pipecat.ai/api-reference/server/services/serializers/plivo), [Twilio](https://docs.pipecat.ai/api-reference/server/services/serializers/twilio), [Telnyx](https://docs.pipecat.ai/api-reference/server/services/serializers/telnyx), [Vonage](https://docs.pipecat.ai/api-reference/server/services/serializers/vonage)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Video               | [HeyGen](https://docs.pipecat.ai/api-reference/server/services/video/heygen), [LemonSlice](https://docs.pipecat.ai/api-reference/server/services/transport/lemonslice), [Tavus](https://docs.pipecat.ai/api-reference/server/services/video/tavus), [Simli](https://docs.pipecat.ai/api-reference/server/services/video/simli)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Classifiers         | [Cloudflare Clef](https://docs.pipecat.ai/api-reference/server/classifiers/clef), [Hume Audio](https://docs.pipecat.ai/api-reference/server/classifiers/hume-audio), [OpenAI Decisions](https://docs.pipecat.ai/api-reference/server/classifiers/openai-decisions), [Typesafe Jev](https://docs.pipecat.ai/api-reference/server/classifiers/jev)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Memory              | [mem0](https://docs.pipecat.ai/api-reference/server/services/memory/mem0)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Vision & Image      | [fal](https://docs.pipecat.ai/api-reference/server/services/image-generation/fal), [Google](https://docs.pipecat.ai/api-reference/server/services/image-generation/google), [Moondream](https://docs.pipecat.ai/api-reference/server/services/vision/moondream)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| Audio Processing    | [Silero VAD](https://docs.pipecat.ai/api-reference/server/utilities/audio/silero-vad-analyzer), [Krisp Viva](https://docs.pipecat.ai/guides/features/krisp-viva), [Koala](https://docs.pipecat.ai/api-reference/server/utilities/audio/koala-filter), [ai-coustics](https://docs.pipecat.ai/api-reference/server/utilities/audio/aic-filter), [RNNoise](https://docs.pipecat.ai/api-reference/server/utilities/audio/rnnoise-filter)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Analytics & Metrics | [OpenTelemetry](https://docs.pipecat.ai/api-reference/server/utilities/opentelemetry), [Sentry](https://docs.pipecat.ai/api-reference/server/services/analytics/sentry)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Community           | [Browse community integrations →](https://docs.pipecat.ai/api-reference/server/services/supported-services)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

📚 [View full services documentation →](https://docs.pipecat.ai/api-reference/server/services/supported-services)

## ⚡ Getting started

Run Pipecat on your local machine, then move your agent processes to the cloud when you're ready. Either way, you'll need [uv](https://docs.astral.sh/uv/getting-started/installation/) — install it first:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Start a new project with the CLI

The quickest path: install the Pipecat CLI and scaffold a new phone or web/mobile bot interactively.

```bash
uv tool install "pipecat-ai[cli]"
pipecat init
```

Follow the [quickstart guide](https://docs.pipecat.ai/getting-started/quickstart) to get your very first bot running, or dive a little deeper into [bootstrapping a project](https://docs.pipecat.ai/pipecat/get-started/build-your-next-bot).

### Add to an existing project

```bash
uv add pipecat-ai
```

To keep things lightweight, only the core framework is included by default. Add extras for the third-party AI services you use:

```bash
uv add "pipecat-ai[option,...]"
```

> **Using pip?** `pip install pipecat-ai` and `pip install "pipecat-ai[option,...]"` work too.

Pipecat runs on Python 3.11 through 3.14. Python 3.15 is not supported yet, because `onnxruntime` publishes no wheels for it. Pin your project to a supported version, for example with `uv python pin 3.14`.

From here, the code examples below are the best way to learn — agents you can run, read, and adapt.

## 🧪 Code examples

- [Focused examples](https://github.com/pipecat-ai/pipecat/tree/main/examples) — small agents that each illustrate one or two specific services or concepts
- [Example apps](https://github.com/pipecat-ai/pipecat-examples) — complete applications you can use as starting points for development

## 🛠️ Developing Pipecat

### Prerequisites

**Minimum Python Version:** 3.11
**Recommended Python Version:** >= 3.12

### Setup steps

1. Clone the repository and navigate to it:

   ```bash
   git clone https://github.com/pipecat-ai/pipecat.git
   cd pipecat
   ```

2. Install development and testing dependencies:

   ```bash
   uv sync --group dev --all-extras \
     --no-extra gstreamer \
     --no-extra local
   ```

3. Install the git pre-commit hooks:

   ```bash
   uv run pre-commit install
   ```

> **Note**: Some extras (local, gstreamer) require system dependencies. See documentation if you encounter build errors.

### Claude Code skills

Install development workflow skills for contributing to Pipecat with [Claude Code](https://claude.ai/code):

```
claude plugin marketplace add pipecat-ai/pipecat
claude plugin install pipecat-dev@pipecat-dev-skills
```

### Running tests

To run all tests, from the root directory:

```bash
uv run pytest
```

Tests run in parallel, one worker per CPU core. Pass `-n 0` to run them in a single process.

Run a specific test suite:

```bash
uv run pytest tests/test_name.py
```

## 🤝 Contributing

We welcome contributions from the community! Whether you're fixing bugs, improving documentation, or adding new features, here's how you can help:

- **Found a bug?** Open an [issue](https://github.com/pipecat-ai/pipecat/issues)
- **Have a feature idea?** Start a [discussion](https://discord.gg/pipecat)
- **Want to contribute code?** Check our [CONTRIBUTING.md](CONTRIBUTING.md) guide
- **Documentation improvements?** [Docs](https://github.com/pipecat-ai/docs) PRs are always welcome

Before submitting a pull request, please check existing issues and PRs to avoid duplicates.

We aim to review all contributions promptly and provide constructive feedback to help get your changes merged.

## 🛟 Getting help

➡️ [Join our Discord](https://discord.gg/pipecat)

➡️ [Read the docs](https://docs.pipecat.ai)

➡️ [Reach us on X](https://x.com/pipecat_ai)

➡️ [Enterprise support](mailto:help@daily.co) for consulting and support agreements

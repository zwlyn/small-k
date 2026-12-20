# AGENTS.md

This file provides guidance to AI coding agents when working with code in this repository.

## 小K项目指令（必须遵守）

本仓库用于研发小K（Small-K）：基于现有 Pipecat 源码、专门面向儿童的 AI 陪伴 Agent。项目的六项核心能力为日常聊天、互动故事、语言启蒙、知识学习、情绪表达和社交能力培养。儿童安全、家庭关系、隐私和真实可用性优先于增加功能。

产品定位见 [D008](docs/small-k/DECISIONS.md#d008)。涉及人格、提示词、对话或记忆的变更，需用合成场景检查同一个小K能否随孩子的成长和当下意愿调整表达。忠诚体现为诚实、守边界和维护孩子的长远利益。不得把长期陪伴写成永久在线、永不遗忘、无条件附和或排他关系的承诺。关闭记忆后仍应提供友善、完整的基本陪伴。

### 1. 每次开始工作前

1. 确认仓库为 `zwlyn/small-k`、当前分支及 HEAD；读取 [README](README.md)、本文件、[交接记录](docs/small-k/HANDOFF.md)、[路线与验收](docs/small-k/ROADMAP.md) 和 [决策记录](docs/small-k/DECISIONS.md)。
2. 查看实际代码、工作树、近期提交及测试结果。仓库文件和实际执行证据优先于历史会话记忆；记录不一致先核实并更新。
3. 续接当前未完成的最高优先级可交付任务。同一轮任务应尽量完成一个从实现到验证的垂直切片，不经用户同意不得大幅改变产品方向、重建技术底座、删除历史实现或大规模重构。
4. 优先从当前仓库已有工作示例和源码寻找可复用能力。旧小K尝试只作为需求、失败经验、测试场景和经验证的模块参考，不能默认搬入全部旧架构。

### 2. 工程边界

- 充分复用现有 Pipecat 原生框架，不重新发明音频流、Frame、Pipeline、Worker、Transport、服务注册、上下文、VAD、轮次、打断或评测机制。对照本文件后续上游规范及相邻示例，采用当前仓库 API，不凭记忆引用已经废弃的接口。
- 优先通过应用层入口、配置、提示词、现有服务、扩展处理器和 Flows 实现儿童特色。建议将产品专属代码置于 `apps/small_k/`，产品评测置于 `evals/small_k/`；这只是预定目录，创建前核实打包与测试配置。除明确必要且有测试覆盖的缺陷修复外，不直接修改 `src/pipecat/`。保留上游版权、LICENSE、原有工程文档和兼容性。
- MVP 以单条实时语音 pipeline 为主，优先验证输入音频→语音识别→对话→适龄安全输出→语音合成→音频回放。支持打断、自然轮次、失败恢复和停止；不能用文字模拟、假接口或脚本化固定回复冒充真人语音闭环。先选择已有可用示例与实际可访问的 ASR/LLM/TTS；服务实现走本文件下方原有 service 规范。
- 不提前构建多 Agent 调度、复杂记忆分层、数十层业务抽象、通用规则引擎或硬件适配全集。仅在清晰的体验缺口、评测失败、性能瓶颈或用户需求证明其必要性时，做最小可逆的扩展。
- 本地模型与云端模型接口可替换；默认采用本地/最少传输优先原则。第三方服务、硬件协议、目标年龄、模型、语音和长期存储策略未经验证或批准不得视为已选定。真实儿童数据不用于云端开发和模型实验。

### 3. 儿童体验、安全和隐私（硬性约束）

- 明确自己是 AI 玩伴，不假装真人、亲属、真人老师或医护人员。友善、短句、适龄、耐心、尊重孩子选择和拒绝；听不清先温和确认，不编造身份、记忆、事实或凭空猜测情绪。
- 优先正常陪伴与共同探索，不把每一次聊天变成教学或连续提问；故事允许选择、打断、继续和退出；语言/知识鼓励尝试，不羞辱、不依赖奖罚。
- 支持儿童与现实家长、老师、同伴的关系。禁止排他性亲密、要求保密、假装有真实感情需要、以离开为由内疚施压、诱导延长使用、操纵依恋或替代照护者。孩子要停止时及时停止，不用话术挽留。
- 阻止不适龄色情、剥削、暴力、危险挑战、自伤、毒品、歧视、隐私索取及危险操作指导。遇到伤害、欺凌、危险、自伤或虐待等披露，给予简短支持，鼓励尽快向安全可信的成人求助；紧急危险引导当地紧急服务/安全成人，不承诺保密、不自行诊断或调查、不要求孩子提供详细身份和地址。家长控制必须考虑危险可能来自照护者，不盲目把披露转给潜在施害者。
- 安全检查不得只依赖系统提示词。对输入、工具/检索、模型输出及语音播放设可测试的边界；流式内容须在可听输出前完成适当的分段安全门控，不得让尚未审核的危险片段先播放。异常、超时或安全判断不可用时采用安全降级；不能绕过门控追求低延迟。
- 家长掌握启用、停止、时长和数据选择；长期记忆须明确启用、最少必要、可查看更正删除，敏感信息不默认保留，儿童的身份与偏好不能靠模型臆断。默认不保存原始音频，不公开真实儿童对话、声纹、照片、家庭资料、账号、位置、密钥、日志或其他可重新识别个人的信息。公开 GitHub 仅使用合成测试数据、脱敏统计及占位配置，任何外发必须有明确授权、必要性和合适的保护。
- 设备侧/服务侧具备家长可停用和安全默认行为；必须测试越狱/诱导类输入、模糊语音、空白输入、网络故障和重复打断。真实儿童参与前必须经监护人授权、成人先行验证和安全审核；不得将实验版直接作为无人监督的儿童产品。

### 4. 以真实交付为完成标准

每个任务必须记录预期体验、可运行入口、实际运行命令、验收场景、结果和未验证的范围。优先使用 Pipecat 的公开接口、`run_test()`、`pipecat eval` 和 Evals，组合确定性单测、端到端语音测试、面向孩子语言的合成场景评测及监护人体验。针对变化回归已通过的能力；记录环境、模型/服务标识及配置（不含密钥）、样本/场景和结果。不得在评测后篡改验收标准以制造通过；不得把 mock、编译、静态检查或 LLM 自评等同于真实语音/产品验收。明确区分 PASS、FAIL、BLOCKED、NOT RUN。

- 新切片交付前至少复核其相关测试、基础冒烟、安全场景和已通过核心行为，失败优先修复，不把错误隐藏在 fallback、跳过测试或过度包装中。
- 实际交付给用户时说明启动方式、能做什么、如何体验、已知限制、测试证据；遇到环境/权限/服务阻塞必须诚实记录，不伪造运行结果。
- 危险行为、安全泄露和停止失效属于发布阻断项；安全和真实性优先于测试通过率。阶段验收要求见 [ROADMAP.md](docs/small-k/ROADMAP.md)。

### 5. GitHub、持续交接和上下文恢复

- GitHub `zwlyn/small-k` 为唯一代码事实源，默认以 `main` 的最新已提交稳定状态为接续基准；有实验/风险变更先用独立分支，验证后按仓库规则合入。禁止 force-push、覆盖用户未提交更改、提交凭证/私有儿童数据或未经确认的破坏性操作。
- 每次成功完成一个可验证切片、遇到明确阻塞或者准备结束会话，都在 [HANDOFF.md](docs/small-k/HANDOFF.md) 更新日期、分支及可识别的代码提交/基线、完成/未完成、实际命令和结果、交付入口、已知问题、下一步最小任务及必要配置占位符。工作中间频繁保存可恢复检查点，不等上下文耗尽才交接；交接记录不能自我引用未来的提交 SHA，可用上一代码提交 SHA 与当前提交说明定位。
- 持久产品或架构决定写入 [DECISIONS.md](docs/small-k/DECISIONS.md)，区分用户已确认、工程默认和待确认；改动有日期、原因及影响，保留被替代决策编号。路线变化同步 [ROADMAP.md](docs/small-k/ROADMAP.md)；对用户入口/功能变化同步 README。
- 原子提交相关代码、测试、配置示例及交接文档，用描述明确的提交信息。推送后检查远端分支/commit 与文件内容；未推送或合并失败必须明确说明，保留可恢复分支或补丁位置。报告实际 commit/PR 链接和验证事实。
- 新会话接手时，重新读取仓库上述文档、确认 HEAD 与交接记录、检查已记录阻塞，运行最小冒烟（若环境允许），直接从当前任务继续。不要要求用户重复完整项目背景或从头设计；必要决策才向用户提问。
- 任何时间可终止、换模型、换 Agent 或换会话，不能丢失开发状态。交接文件只记录对未来工作有用且可脱敏的事实；不保存完整聊天、私密资料、链式思考或密钥。

以下为原始 Pipecat 工程规范，对底层框架和本项目相关工程实施继续有效。小K专属产品约束与之相结合，遇到冲突以儿童安全和用户明确确认的项目方向为先；不得以此放弃上游兼容性或已有测试规范。

## Project Overview

Pipecat is an open-source Python framework for building real-time voice and multimodal conversational AI agents. It orchestrates audio/video, AI services, transports, and conversation pipelines using a frame-based architecture.

## Common Commands

```bash
# Setup development environment
uv sync --group dev --all-extras --no-extra gstreamer --no-extra local

# Install pre-commit hooks
uv run pre-commit install

# Run all tests (in parallel, one worker per CPU core; `-n 0` runs them in one process)
uv run pytest

# Run a single test file
uv run pytest tests/test_name.py

# Run a specific test
uv run pytest tests/test_name.py::test_function_name

# Preview changelog
uv run towncrier build --draft --version Unreleased

# Check changelog fragment names (CI runs this on every PR)
uv run python scripts/check-changelog-fragments.py

# Run a behavioral eval scenario against a running bot (started with `python bot.py`)
pipecat eval run scenarios/<name>.yaml --bot-url ws://localhost:7860/ws

# Run the full release-eval suite (spawns bots from a manifest, runs scenarios in parallel)
pipecat eval suite evals/release/manifest.yaml -p <bot-pattern> -s <scenario>

# Judge saved simulation conversations (<stem>.conversation.json) again, without the bot
pipecat eval judge scenarios/<name>.yaml -s <scenario> logs/*.conversation.json -o judged.jsonl

# Lint and format check
uv run ruff check
uv run ruff format --check

# Update dependencies (after editing pyproject.toml)
uv lock && uv sync

# Refresh the Pipecat UI component snapshot vendored into the CLI's React client templates
node scripts/cli/sync-pipecat-ui.mjs
```

## Architecture

### Frame-Based Pipeline Processing

All data flows as **Frame** objects through a pipeline of **FrameProcessors**:

```
[Processor1] → [Processor2] → ... → [ProcessorN]
```

**Key components:**

- **Frames** (`src/pipecat/frames/frames.py`): Data units (audio, text, video) and control signals. Flow DOWNSTREAM (input→output) or UPSTREAM (acknowledgments/errors).

- **FrameProcessor** (`src/pipecat/processors/frame_processor.py`): Base processing unit. Each processor receives frames, processes them, and pushes results downstream.

- **Pipeline** (`src/pipecat/pipeline/pipeline.py`): Chains processors together.

- **ParallelPipeline** (`src/pipecat/pipeline/parallel_pipeline.py`): Runs multiple pipelines in parallel.

- **Transports** (`src/pipecat/transports/`): Transports are frame processors used for external I/O layer (Daily WebRTC, LiveKit WebRTC, WebSocket, Local). Abstract interface via `BaseTransport`, `BaseInputTransport` and `BaseOutputTransport`.

- **Workers (`src/pipecat/workers/`)**: A **worker** is the top-level runnable unit (it replaces the old "pipeline task"). `BaseWorker` (`src/pipecat/workers/base_worker.py`) is the abstract base: it owns activation, end/cancel, bus subscription, job RPC, and a default `run()` for bus-only workers. `WorkerParams` configures it. Specialized workers live under `src/pipecat/workers/llm/` (`LLMWorker` adds `@tool` collection; `LLMContextWorker` adds an `LLMContext` plus aggregator pair) and `src/pipecat/workers/ui/` (`UIWorker`).

- **Pipeline Worker (`src/pipecat/pipeline/worker.py`)**: `PipelineWorker` is the `BaseWorker` subclass that wraps a user-defined pipeline — the common single-bot case. It sends the first frame, `StartFrame`, so processors know they can start processing and pushing frames, and internally wraps the pipeline with a source processor (before the pipeline) and a sink processor (at the end) used for error handling, worker-level events, heartbeat monitoring, etc. Optional `bridged=` adds bus edge processors so the pipeline can exchange frames with other workers. `PipelineTask` is a deprecated (1.3.0) alias — construct `PipelineWorker` instead.

- **Worker Runner (`src/pipecat/workers/runner.py`)**: `WorkerRunner` is the high-level entry point for executing workers. It owns the shared `WorkerBus` and `WorkerRegistry` and handles signal management (SIGINT/SIGTERM) for graceful shutdown. Register workers with `await runner.add_workers(*workers)`, then `await runner.run()`. By default (`auto_end=True`) the runner ends once every root worker finishes — so a single-pipeline bot ends when its pipeline does; pass `auto_end=False` for long-lived hosts (e.g. a FastAPI server) that add/remove workers across sessions. `PipelineRunner`, and passing a worker directly to `run(worker)`, are deprecated (1.3.0).

- **Services** (`src/pipecat/services/`): 60+ AI provider integrations (STT, TTS, LLM, etc.). Extend base classes: `AIService`, `LLMService`, `STTService`, `TTSService`, `VisionService`.

- **Serializers** (`src/pipecat/serializers/`): Convert frames to/from wire formats for WebSocket transports. `FrameSerializer` base class defines `serialize()` and `deserialize()`. Telephony serializers (Twilio, Plivo, Vonage, Telnyx, Exotel, Genesys, Amazon Connect) handle provider-specific protocols and audio encoding (e.g., μ-law).

- **RTVI** (`src/pipecat/processors/frameworks/rtvi/`): Real-Time Voice Interface protocol bridging clients and the pipeline. `RTVIProcessor` handles incoming client messages (text input, audio, DTMF keypresses, function call results). `RTVIObserver` converts pipeline frames to outgoing messages: user/bot speaking events, transcriptions, LLM/TTS lifecycle, function calls, metrics, and audio levels. The protocol's specification lives in `rtvi/spec/`: a change to what the server sends or accepts goes in `MESSAGES` there too, and a released version's wire format never changes — see `rtvi/spec/README.md`.

- **Observers** (`src/pipecat/observers/`): Monitor frame flow without modifying the pipeline. Passed to `PipelineWorker` via the `observers` parameter. Implement `on_process_frame()` and `on_push_frame()` callbacks.

### Workers, Bus, and Jobs

Beyond the single-pipeline case, Pipecat supports multiple cooperating **workers** coordinated by a shared bus (folded in from the former `pipecat-subagents` package). Terminology note: a "worker" is a runnable unit, "task" now refers only to asyncio tasks, and cross-worker RPC uses "jobs" and "job groups".

- **Bus** (`src/pipecat/bus/`): `WorkerBus` is the abstract pub/sub message bus; `AsyncQueueBus` (`bus/local/async_queue.py`) is the default in-process implementation, with `PgmqBus` / `RedisBus` (`bus/network/`) for distributed workers. Typed messages live in `bus/messages.py` (a `BusMessage` hierarchy split into normal-priority data messages and high-priority system messages, covering frame transport, worker lifecycle, and job RPC). `BusBridgeProcessor` (`bus/bridge_processor.py`) bridges a pipeline to the bus; `BusSubscriber` is the receive-side mixin.

- **Registry** (`src/pipecat/registry/`): `WorkerRegistry` tracks local and remote workers. The runner manages registration; code uses `watch(name, handler)` (or the `@worker_ready(name=...)` decorator) to be notified when a named worker becomes ready.

- **Jobs** (`src/pipecat/pipeline/job_context.py`, `job_decorator.py`, `worker_ready_decorator.py`): A worker exposes handlers with `@job(name=..., sequential=...)`. A caller opens `async with self.job(worker_name, ...)` (single worker) or `self.job_group(*worker_names, ...)` (fan-out) to send a request and await `JobStatus` results / streamed updates over the bus.

- **LLM tools** (`src/pipecat/workers/llm/tool_decorator.py`): On an `LLMWorker`, methods marked `@tool` are auto-collected and registered with the LLM service (supports `cancel_on_interruption` and `timeout`).

Runnable examples live in `examples/multi-worker/` (local handoff, distributed handoff via pgmq/redis, parallel debate, remote proxy, UI worker).

### Important Patterns

- **Context Aggregation**: `LLMContext` accumulates messages for LLM calls; the aggregators created by `LLMContextAggregatorPair` keep it updated with user and assistant turns

- **Turn Management**: Turn management is done through `LLMUserAggregator` and
  `LLMAssistantAggregator`, created with `LLMContextAggregatorPair`

- **User turn strategies**: Detection of when the user starts and stops speaking is done via user turn start/stop strategies. They push `UserStartedSpeakingFrame` and `UserStoppedSpeakingFrame` respectively.

- **Interruptions**: Interruptions are usually triggered by a user turn start strategy (e.g. `VADUserTurnStartStrategy`), but any processor can trigger one by calling `await self.broadcast_interruption()`, which broadcasts an `InterruptionFrame` both upstream and downstream. The old `push_interruption_task_frame_and_wait()` is deprecated and delegates to `broadcast_interruption()`.

- **Uninterruptible Frames**: These are frames that will not be removed from internal queues even if there's an interruption. Every frame carries an `interruptible` flag, True by default; a frame class such as `EndFrame` or `StopFrame` declares `interruptible: bool = field(default=False, init=False)` to be uninterruptible by default, and setting the flag on a frame before pushing it decides for that frame alone. A frame that must act after the bot speaks, such as a transfer, needs `interruptible = False` on both it and the `TTSSpeakFrame` before it, so the user talking over the bot can't drop either one.

- **Frames are the primary public interface**: Some classes have public methods that do the same work as a frame. When the frame gets the job done, prefer it, and don't add a new method that duplicates it. Use the method only when the work has to happen outside the frame order: a method acts at once, ahead of frames already queued. A method that duplicates a frame says so in its docstring and names the frame.

- **Events**: Most classes in Pipecat have `BaseObject` as the very base class. `BaseObject` has support for events. Events can run in the background in an async task (default) or synchronously (`sync=True`) if we want immediate action. Synchronous event handlers need to execute fast.

- **Async Task Management**: Always use `self.create_task(coroutine, name)` instead of raw `asyncio.create_task()`. The `TaskManager` automatically tracks tasks and cleans them up on processor shutdown. Use `await self.cancel_task(task, timeout)` for cancellation.

- **Keep `process_frame` fast**: a processor handles one frame at a time, so whatever `process_frame` is doing, every other frame arriving at that processor waits, and everything behind the processor in the pipeline waits with them. System frames jump the queue (`StartFrame` first, then `SystemFrame`, then the rest) but cannot interrupt a call in progress. Never do slow work inside `process_frame` (model inference, a blocking call, a long await): hand it to a task created with `self.create_task()` and push the result when it is ready. `SegmentedSTTService` transcribes each speech segment in a background task for this reason; transcribing inline held the input audio frames behind it, so a VAD downstream could not analyze them until it finished.

- **Error Handling**: Use `await self.push_error(msg, exception, fatal)` to push errors upstream. Services should use `fatal=False` (the default) so application code can handle errors and take action (e.g. switch to another service).

- **Accessing the worker**: Reach the running worker via the `pipeline_worker` property on `FrameProcessor` and the `pipeline_worker` field on `FunctionCallParams`. Both are required once the processor is set up (the property raises if accessed before setup). The old `pipeline_task` accessor is deprecated (1.3.0).

### Key Directories

| Directory                  | Purpose                                            |
| -------------------------- | -------------------------------------------------- |
| `src/pipecat/frames/`      | Frame definitions (100+ types)                     |
| `src/pipecat/processors/`  | FrameProcessor base + aggregators, filters, audio  |
| `src/pipecat/pipeline/`    | Pipeline orchestration; PipelineWorker + job RPC   |
| `src/pipecat/workers/`     | Worker model: BaseWorker, runner, LLM/UI workers   |
| `src/pipecat/bus/`         | Inter-worker message bus (local + pgmq/redis)      |
| `src/pipecat/registry/`    | Worker registry (local + remote tracking)          |
| `src/pipecat/services/`    | AI service integrations (60+ providers)            |
| `src/pipecat/transports/`  | Transport layer (Daily, LiveKit, WebSocket, Local) |
| `src/pipecat/serializers/` | Frame serialization for WebSocket protocols        |
| `src/pipecat/observers/`   | Pipeline observers for monitoring frame flow       |
| `src/pipecat/audio/`       | VAD, filters, mixers, turn detection, DTMF         |
| `src/pipecat/turns/`       | User turn management                               |
| `src/pipecat/adapters/`    | LLM adapters (`llm/`): context/tools conversion    |
| `src/pipecat/runner/`      | Development runner (multi-transport bot hosting)   |
| `src/pipecat/cli/`         | `pipecat` CLI (`init`, `eval`)                     |
| `src/pipecat/evals/`       | Behavioral eval framework (run via `pipecat eval`) |
| `src/pipecat/metrics/`     | Metrics data models                                |
| `evals/`                   | Eval suites; `evals/release/` is the release suite |

## Code Style

- **Docstrings**: Google-style. Classes describe purpose; `__init__` has `Args:` section; dataclasses use `Parameters:` section.
- **Deprecations**: Every deprecation needs a `.. deprecated:: <version>` directive in the docstring (never inline `[DEPRECATED]` tags) — it's the registry's source of truth. Its body must **lead with the replacement as the first reference** — `Use :class:`X` instead.` / `Moved to :mod:`X`.` / `Merged into :class:`X`.` — or state `No replacement.` explicitly; **never lead with a contextual reference** (the deprecated thing itself, a `DeprecationWarning`, or a related-but-not-replacement API), and don't rely on incidental words like "no longer" to signal no-replacement. Prefer Sphinx roles (`:class:`/`:meth:`/`:func:`/`:attr:`/`:mod:`) over plain backticks, but use a backtick when a role wouldn't resolve (aliases like `Service.Settings`, usage idioms, parameters). For the runtime warning: **classes, functions, methods, and properties** use the PEP 702 `@deprecated` decorator from `pipecat.utils.deprecation` with a string-literal message matching the canonical template — `` `Subject` is deprecated since X.Y.Z and will be removed in A.B.C. Use `Replacement` instead. `` — where the removal is a concrete version (e.g. `2.0.0`, never "a future release") and the tail is `No replacement.` when nothing replaces it. Parameters, fields, module moves, and behavior/value changes can't use the decorator — call `warn_deprecated(message, stacklevel=...)` from `pipecat.utils.deprecation`, never `warnings.warn` directly, with a literal message in the same template and `stacklevel` pointing at the caller's code where it can. Enforced by `tests/test_deprecation_markers.py`; full conventions in `CONTRIBUTING.md`.
- **Linting**: Ruff (line length 100). Pre-commit hooks enforce formatting.
- **Type hints**: Required for complex async code.
- **Dataclass vs Pydantic**: Use `@dataclass` for frames and internal pipeline data (high-frequency, no validation needed). Use Pydantic `BaseModel` for configuration, parameters, metrics, and external API data (benefits from validation and serialization). Specifically:
  - `@dataclass`: Frame types, context aggregator pairs, internal data containers
  - `BaseModel`: Service `InputParams`, transport/VAD/turn params, metrics data, API request/response models, serializer params

### Docstring Example

```python
class MyService(LLMService):
    """Description of what the service does.

    More detailed description.

    Event handlers available:

    - on_connected: Called when we are connected

    Example::

        @service.event_handler("on_connected")
        async def on_connected(service, frame):
            ...
    """

    def __init__(self, param1: str, **kwargs):
        """Initialize the service.

        Args:
            param1: Description of param1.
            **kwargs: Additional arguments passed to parent.
        """
        super().__init__(**kwargs)


# Pydantic params class with a deprecated field
class MyParams(BaseModel):
    """Configuration parameters for MyService.

    Parameters:
        new_setting: Replacement for ``old_setting``.
        old_setting: Legacy setting, no longer used.

            .. deprecated:: 1.2.0
                Use ``new_setting`` instead. Will be removed in 2.0.0.
    """

    new_setting: str = "default"
    old_setting: str | None = None
```

## Writing for Future Readers

This applies to everything that documents the code — comments, docstrings, commit messages, changelog entries, PR descriptions. Write for a future reader of the codebase, NOT for whoever is reviewing and collaborating on the work right now.

- **Leave the current moment out of it.** Detail that feels important while making a change — alternatives considered and not taken, what the code used to do, shorthand that only made sense while the work was in progress — usually isn't worth a future reader's time, and may not even make sense to them. Include it only when they genuinely need it to understand the code as it stands.
- **Match the weight of the prose to the code.** Keep it general, high-level, and concise. Reserve long comments for architecturally salient pieces, genuinely tricky sections, or decisions non-obvious enough that a reader would otherwise be puzzled. Routine code needs a short note or none at all.
- **Litmus test for commits, changelogs, and comments:** every sentence must answer "what does the code do now?" — not "what happened while we worked on it." Write comments as if the code had always existed in its current form: a comment earns its place only by stating a constraint or non-obvious decision the code can't show. If a sentence describes a superseded implementation, a rejected alternative, verification performed, or argues the change is correct, delete it. Rationale is allowed only as a trailing note when its absence would puzzle a future reader.

## Service Implementation

Before writing a new service, plan it with the `pipecat-architecture` skill (`.claude/skills/pipecat-architecture/SKILL.md`, `new <what to build>`): it picks the base class, lists what the base already handles so the service doesn't rebuild it or keep its own copy of that state, and names the sibling services to follow.

When adding a new service:

1. Extend the appropriate base class (`STTService`, `TTSService`, `LLMService`, etc.)
2. Implement required abstract methods
3. Handle necessary frames
4. By default, all frames should be pushed in the direction they came
5. Push `ErrorFrame` on failures
6. Add metrics tracking via `MetricsData` if relevant
7. Follow the pattern of existing services in `src/pipecat/services/`

### Expression adapters

A TTS service performs expressive conversation's tags through an expression adapter, a `BaseExpressionAdapter` (`src/pipecat/adapters/tts/base_expression_adapter.py`); provider adapters live in `src/pipecat/adapters/tts/services/`. When adding one:

- Add an adapter only for a model that performs sounds, deliveries or emphasis; pauses alone don't qualify. Choose it by model or voice in `get_expression_adapter()`, returning `BaseExpressionAdapter()` for a model that performs none.
- Declare what the service performs in `ExpressionCapabilities`, by the provider's own names. Where the provider takes free text, set `allows_free_text_delivery` or `allows_free_text_sounds` for that kind instead of listing names.
- Map each universal name (`ExpressionDelivery`, `ExpressionSound`) the provider names differently in `service_vocabulary`, keyed by members.
- A name the provider performs that has no universal name gets one in the enums: one spelling per word, an adjective for a delivery and a base word for a sound. Synonyms stay distinct, and sounds that aren't a voice get none. Add the adapter to `ADAPTERS` in `tests/test_universal_names.py`, which checks that every declared voice is reached.
- Set markup apart from the words with spaces, and have the service report provider markup in its word timestamps as one bracketed word, so word tracking lines up.
- Add an example in `examples/expressive-conversation/` and an entry in `evals/release/manifest.yaml`.

### Realtime services and context edits

`docs/architecture/realtime-context-edits/README.md` records what each realtime (speech-to-speech) LLM service does in its provider's conversation with an `LLMMessagesAppendFrame`, an `LLMMessagesUpdateFrame` or an `LLMMessagesTransformFrame`: one table row per service, with a notes column for what is particular to it.

- A change to how a service appends, removes or inserts messages, to the role a message gets at the provider, or to how a session starts from a history, changes that service's row.
- A new realtime service gets a row, and its class docstring points to the file. `tests/test_realtime_context_edits_table.py` checks both.
- A new limit gets its reason in the file: in the row's notes when the provider imposes it, or as an entry under "Known gaps" when the service could do more.
- A service whose provider deletes items reports the item of a turn the user spoke as soon as the provider creates it (`RealtimeContextSync.record_user_speech_provider_item`), so an `LLMMessagesUpdateFrame` that arrives before the turn reaches the `LLMContext` deletes it too.

## Testing

**Unit tests.** Test utilities live in `src/pipecat/tests/utils.py`. Use `run_test()` to send frames through a pipeline and assert expected output frames in each direction. Use `SleepFrame(sleep=N)` to add delays between frames.

**Tests use the public API.** A test that reads private state or patches private methods checks how the code works rather than what it does, and breaks when the internals change. So a test reads and sets state only through public classes, methods, events and frames: no `obj._x`, no private import from `pipecat`, no patching a private method or attribute. A test's own subclass may still use its base class's protected members through `self`. Don't make something public only so a test can reach it; test the behavior it produces instead. `scripts/check-test-private-access.py` enforces this (pre-commit and CI) against `scripts/test-private-access-baseline.txt`, the accesses that predate the rule, which can only shrink: after removing some, run the script with `--update`.

To test code that talks to something outside (an SDK client, a WebSocket, an HTTP session), fake that thing and put the fake in at the public name the module imports, such as `pipecat.transports.daily.transport.CallClient`, or pass it to the constructor. The fake records what it is asked to do and fires the outside's events the way the real one does, from another thread if the real one does. Run the code in a pipeline, with `run_test()` or a `PipelineWorker`, and drive it with frames, public methods and the fake's events. Then check the frames it pushes, the events it emits (`add_event_handler`) and what the fake received. For timing, patch the module's `time` or `asyncio` with a fake clock rather than a private constant, and wait for a condition rather than a fixed sleep. To check that something did not happen, let the pipeline drain first (`flush_pipeline()`).

**Behavioral evals.** `pipecat.evals` (`src/pipecat/evals/`) drives a *real bot* end-to-end and checks its behavior — use it to confirm a feature works (interruptions, function calls, vision, multi-turn, transcription, DTMF) rather than only checking frame plumbing. A **scenario** is one such check: a conversation to hold with the bot and how to decide whether the bot behaved properly. A YAML file lists one or more under `scenarios:`, each with a `name:`, and any scenario key at the file's top level is the default for all of them (a scenario that sets the same key replaces it whole). Each runs on its own, against its own bot, named `<file>/<scenario>`. The harness connects to the bot's **eval transport** as an RTVI client, plays the user's side (synthesizing audio in audio mode), and judges the bot's side.

There are two kinds of scenario, told apart by the scenario's keys:

- A **scripted** scenario (`turns:`) writes the user's turns out, each with `expect:` assertions on the events the bot emits back: latency, `text_contains` and `text_excludes`, `text_matches` regular expressions the text must match, an expected `function_call` (with an `eval:` to judge the call by its name and arguments, where `args:` cannot match verbatim), the turn-completion `marker` the LLM produced (`llm_marker` with `marker: complete | short | long | incomplete`, plus `marker_first`, `markers` and `text_after` checks on the response's raw text), or an LLM judge of the reply. Deterministic input, so it pins one behavior; scenarios are reusable across bots. A run's result records each turn's expectations with what they matched, so a passed run keeps the marker it saw.
- A **simulated** scenario, a simulation for short (`persona:` and `goal:`), lets an LLM play a caller who pursues the goal and hangs up with an `end_call` tool. A judge then reads the whole conversation, the bot's tool calls in place, and decides whether the bot did its job (`success:`, prose) and how each reply scored on the `metrics:`. A judged metric (`criterion`, optionally `min_score`) says what every reply should be and scores the share of turns that satisfied it; a measured one (`measure: turns | duration | words | latency` with `min_value` / `max_value`, or `measure: function_calls` with the `calls` the bot should make, `[]` for none) is computed from the run. A run passes when the goal is met and no metric falls short, and a simulation's `runs` must all pass.

To confirm a behavior while developing:

1. Run the bot with the dev runner: `python bot.py --port 7860`
2. Run a scenario of either kind against it: `pipecat eval run scenarios/<name>.yaml --bot-url ws://localhost:7860/ws -v`

Every simulation run saves its conversation (what each side said and the bot's function calls) to `<stem>.conversation.json`, in the format the `pipecat.evals.conversation` module docstring describes. `pipecat eval judge <scenario.yaml> -s <name> <files...>` judges saved conversations again against a simulation's `success` and judged metrics, or a rubric's (an entry with `success:` and no `persona:` or `turns:`, `EvalRubric`), with a reason for every verdict and without the bot; from Python, `EvalSimulationJudge(simulation).judge(messages)` (`src/pipecat/evals/simulation_judge.py`) does the same. Use it to tune a criterion's wording on runs you already have. `EvalConversationObserver` (`pipecat.evals.conversation_observer`) records the same file from a bot's own pipeline, so a real call is judged the same way.

For many bots at once, `pipecat eval suite <manifest.yaml>` spawns each bot and runs its scenarios in parallel; a manifest lists both kinds under `scenarios:`, and `-k simulation` runs only the simulations. A manifest entry may also carry a `runner_body:` (the `/start` body the bot would normally get, as a `path:` to a file or inline `data:`), a `concurrency:` cap of its own, and a `name:` that labels its runs when several entries share one bot. Reusable scenarios and the pre-release validation manifest live in `evals/release/` — see its `README.md` for the full workflow (prerequisites: `TYPESAFE_API_KEY` exported for the Jev judge, a local Ollama `gemma4:12b` for the judge's explainer and the simulated caller, plus Kokoro/Moonshine for audio mode) and the `pipecat.evals.script` and `pipecat.evals.simulation` module docstrings for the two file formats.

From Python, `EvalScenarioFile.load(path)` (`src/pipecat/evals/scenario.py`) reads a file and holds its scenarios, each of whichever kind it is, and `EvalSession.from_scenario(scenario, bot_url, params=EvalSessionParams(...)).run()` (`src/pipecat/evals/session.py`) runs one, building the scripted or simulation session the scenario needs; `EvalSessionParams` is how the run behaves (timeouts, recording, caching, teardown), the services it uses are keyword arguments, and the result is an `EvalScriptResult` or an `EvalSimulationResult` (`src/pipecat/evals/results.py`).

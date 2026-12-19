# 小K持续交接记录

**每次新会话/新 Agent 开始工作先读本文件，再读根目录 README、AGENTS.md、[ROADMAP.md](ROADMAP.md)、[DECISIONS.md](DECISIONS.md) 和 [PIPECAT_SOURCE_REVIEW.md](PIPECAT_SOURCE_REVIEW.md)。** 以 GitHub 当前分支、代码和真实测试为准；若本文件与现状不符先核实更新。

## 当前检查点

- 日期：2026-12-19（中国时间）。
- 仓库：[zwlyn/small-k](https://github.com/zwlyn/small-k)，默认分支 `main`，公开仓库。
- 本轮源码审查基线：[`60c4804cf81ab734c48f6494f511bb8c938281f1`](https://github.com/zwlyn/small-k/commit/60c4804cf81ab734c48f6494f511bb8c938281f1)。本次只补充审查报告、交接入口；没有业务代码变更。用 Git 日志查找文档更新后的当前 HEAD。
- 阶段：S0 项目约束和源码能力分析已推进；S1 最小实时语音闭环待进行。尚无小K语音产品的可运行、可发布验证证据。
- 最新目标：充分理解、复用 Pipecat 现有功能，并通过真实运行验证儿童陪伴目标。详细能力映射、源码入口和候选配置见 [PIPECAT_SOURCE_REVIEW.md](PIPECAT_SOURCE_REVIEW.md)。

## 已确认事实

- Pipecat 源码、示例、测试、Evals、Python >=3.11 和 BSD-2-Clause 许可证均在仓库。
- 源码静态审查覆盖 Frame/Pipeline/Worker、Transport、本地 FunASR/SenseVoice、OpenAI-compatible Chat Completions、Kokoro/Piper/XTTS、轮次/打断、LLMContext/摘要、Mem0、Flows、Tone/Voice Reader、multi-worker、评测与延迟监测。
- `examples/getting-started/06a-voice-agent-local.py` 是本地麦克风入口（但默认使用云服务），`06-voice-agent.py` 为网络 Transport 模板；`voice-funasr.py` 和 `voice-kokoro.py` 提供可组合服务的参考。
- FunASR 默认英文语言设置，中文须显式配置；Kokoro 支持中文语言映射，但需验证实际中文音色。OpenAILLMService 的 base_url 使用 Chat Completions API，需要实测本地端点兼容性。上述均为源码证据，不是运行通过。
- 不将 Pipecat 的 Mem0/JSON 持久化和 alpha 情绪感知直接用于儿童真实数据。儿童特有策略、播放前安全门控、年龄适配、家长控制、隐私和数据隔离是小K产品层工作。

## 验证记录

| 项目 | 状态 | 证据或说明 |
| --- | --- | --- |
| GitHub 访问、版本及文档读取 | PASS | 已读取固定 SHA 的项目文档、源码、参考示例及评测文件。 |
| Pipecat 功能与源码对齐 | PASS（静态审查） | [PIPECAT_SOURCE_REVIEW.md](PIPECAT_SOURCE_REVIEW.md)；不是全量审计或运行验收。 |
| Pipecat 基线安装/真实语音 | NOT RUN | 尚未验证依赖、驱动、音频设备、模型权重和服务。 |
| 小K六项核心能力 | NOT RUN | 尚无专属可运行实现或真实评估数据。 |
| 安全评测与成人体验 | NOT RUN | S1 必须纳入。 |
| 真实儿童试用 | NOT RUN | 禁止提前试用；需要安全审核、成人先行验证及监护人授权。 |

## 下一项任务（待用户推进 S1）

1. 从 [PIPECAT_SOURCE_REVIEW.md](PIPECAT_SOURCE_REVIEW.md) 的候选入口开始，确认电脑本地麦克风/浏览器、Python/uv、中文 ASR/LLM/TTS 的实际条件；优先组合 FunASR（明确中文）、OpenAI-compatible 本地端点、Kokoro（中文音色），备选 Piper/XTTS 或已授权可用服务。选型仍待验证，避免预先锁定。
2. 安装最少依赖，使用合成/成人音频验证选中的上游例子，再增加小K专属应用级角色、适龄策略与先审后播安全边界；不重写 Frame、Pipeline、VAD、轮次、打断、上下文或测试引擎。
3. 实际测试十轮对话、犹豫停顿、短句/空转录、语音打断、停止、已听到的上下文、安全和服务故障。基于仓库已有 scripted Evals 迁移中文场景，记录实际运行命令、延迟、成人体验和脱敏证据。
4. 交付真实启动命令、示例配置和测试结果，更新交接记录及 GitHub；如阻塞，保留可复现情况和所需权限/依赖，不宣称已通过。

当前还没有已确认的小K产品运行命令。用户此次要求先理解和分析源码，尚未开始 S1 业务实现。后续不应从头重复本轮审查，按实际环境验证上述建议即可。

## 每轮更新要求（保持简洁、真实、可恢复）

用最近一次记录覆盖「当前检查点/下一项任务」，重要历史在 Git 提交及 DECISIONS 中保留。每次阶段结束、阻塞、准备切会话或安全检查点都更新：

- 更新时间、任务/阶段、分支、已提交代码 SHA 或明确基线，远端同步情况、PR（若有）。
- 已实现的功能、涉及的真实文件/入口；哪些内容仅设计、未实现或未合并。
- 实际安装/启动/测试命令，环境和模型/服务标识（不得包含密钥），结果 PASS / FAIL / BLOCKED / NOT RUN，脱敏证据位置。
- 已知失败、未验证项目、安全与隐私风险、需要用户确认的实质性决策。
- 下一项优先任务、具体文件/复现步骤、完成条件；若恢复需要未提交修改，注明安全可恢复分支或补丁位置。
- 如该记录与代码同一次提交，可以记录前一代码提交 SHA 并说明当前 HEAD 包含交接文档；不要伪造未来提交 SHA。

交接给新会话的最小指令：“接管 GitHub zwlyn/small-k。读取 README.md、AGENTS.md、docs/small-k/HANDOFF.md、ROADMAP.md、DECISIONS.md，核对 main/当前工作分支与最新提交，复现最小验证，然后从 HANDOFF 的下一项任务继续。按项目规则完成可运行交付、真实测试、记录与提交。”

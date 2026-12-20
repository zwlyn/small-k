# 小K持续交接记录

**新会话先读 README、AGENTS.md、[ROADMAP.md](ROADMAP.md)、[DECISIONS.md](DECISIONS.md)、[PIPECAT_SOURCE_REVIEW.md](PIPECAT_SOURCE_REVIEW.md) 及本文件。**

## 当前检查点

- 日期：2026-12-20（中国时间）。
- 仓库：zwlyn/small-k，main；探索版代码基线 `3948cfc8f838c1beffe2e86590e9dc9c926a8b74`。
- 本轮仅更新文档。已将「赛博朋克挚友」定位记入 [D008](DECISIONS.md#d008)，同步 README、AGENTS、成长场景和交接。文档检查见下表。成长适配与跨会话记忆仍是目标，未改变程序或重打包。下一步仍为 S1 成人实机验证，增加离开时停止且不挽留场景。
- S1 探索版 0.1.0：新增 [应用入口及说明](../../apps/small_k/preview/README.md)、真实 Pipecat 文本 Pipeline、可选本地语音 Pipeline、Windows x64 自解包启动器及打包脚本、[合成数据冒烟测试](../../tests/small_k/preview_smoke.py)。仅限成人测试，S1 尚未通过完整验收。
- 指定模型服务地址作为私有打包参数嵌入交付 EXE，不写入公开仓库；API Key 仅由用户手动输入于应用窗口。TLS 使用 OS 信任/可选 CA，不关闭证书校验。
- 启动器封装原生 Pipecat 源码和 uv 0.9.18，初次运行安装 Python 3.12/依赖；语音模式额外安装 FunASR、Kokoro、PyAudio，并在首次打开语音会话时加载或下载模型。Windows 实际运行待验证。
- 六个模式是提示词探索入口，不是完成的 Flows/学习课程。长期记忆、情绪分类、家长控制和完整安全分类器未实现。当前基础安全门控缓冲整条回复、拒绝明显内部推理或规则匹配风险；不能据此宣称儿童安全已达标。

## 验证记录

| 项目 | 状态 | 证据 |
| --- | --- | --- |
| D008 文档一致性 | PASS（静态） | 对照 GitHub 基线检查五份文档的变更范围、D008 引用和阶段顺序。新增行为场景 NOT RUN。 |
| 基线源码获取及核心依赖安装 | PASS（Linux） | `uv venv --python <Python3.12> .venv`，`uv pip install --python .venv/bin/python -e .` |
| Python 编译 | PASS | `.venv/bin/python -m py_compile apps/small_k/preview/*.py` |
| 原生 Pipecat 文本管线 | PASS（本地合成 SSE API） | `.venv/bin/python tests/small_k/preview_smoke.py`：发现模型、两轮 streaming Chat Completions、上下文保留、推理文本拒绝、会话取消。没有真实模型调用。 |
| Windows x64 依赖解析 | PASS（静态） | uv pip compile pyproject.toml --python-version 3.12 --python-platform x86_64-pc-windows-msvc；加 --extra funasr --extra kokoro --extra local 同样解析完成。没有在 Windows 实际安装。 |
| Windows EXE 交叉编译 | PASS | Go 1.24.11；PE32+ x86-64；内嵌 CRC/源码/uv/许可证/私有配置核验。 |
| Tk GUI 实际运行 | BLOCKED | Linux 环境无 DISPLAY；导入和 py_compile 通过，不代表 UI 渲染通过。 |
| 用户指定 HTTPS API、真实语音/打断/停止延迟 | NOT RUN | 需要用户电脑、手动输入 API Key、可信自签 CA、音频设备及真实模型服务。 |
| 真实儿童试用/安全验收 | NOT RUN | 禁止提前试用或无人监督使用。 |

## 下一项任务

1. 用户在 Windows 11 运行交付 EXE，先选 1 验证依赖安装、界面、通过手工 Key 读取模型并使用真实端点。若 CA 证书失败，使用可信根证书（勿关闭校验）；如 /models 不被支持，手填模型 ID。
2. 退出后选择 2 开启语音依赖，使用耳机和成人语音，验证中文 STT/TTS、音色、停顿、打断、十轮交流、停止/故障恢复，记录实际延迟。若首次模型下载失败，记录确切错误再调整。
3. 依真实体验修复问题；验证输入和输出门控完整性、播放及打断、取消与上下文、家长控制与数据隐私。当前仅有基础门控，完整儿童版需后续安全测试。
4. 完成真实端到端验证后，才进入 Flows 互动故事等更深能力；按 [ROADMAP.md](ROADMAP.md) 推进，保持基于 Pipecat 原生框架。

## 每轮更新要求（保持简洁、真实、可恢复）

用最近一次记录覆盖「当前检查点/下一项任务」，重要历史在 Git 提交及 DECISIONS 中保留。每次阶段结束、阻塞、准备切会话或安全检查点都更新：

- 更新时间、任务/阶段、分支、已提交代码 SHA 或明确基线，远端同步情况、PR（若有）。
- 已实现的功能、涉及的真实文件/入口；哪些内容仅设计、未实现或未合并。
- 实际安装/启动/测试命令，环境和模型/服务标识（不得包含密钥），结果 PASS / FAIL / BLOCKED / NOT RUN，脱敏证据位置。
- 已知失败、未验证项目、安全与隐私风险、需要用户确认的实质性决策。
- 下一项优先任务、具体文件/复现步骤、完成条件；若恢复需要未提交修改，注明安全可恢复分支或补丁位置。
- 如该记录与代码同一次提交，可以记录前一代码提交 SHA 并说明当前 HEAD 包含交接文档；不要伪造未来提交 SHA。

交接给新会话的最小指令：“接管 GitHub zwlyn/small-k。读取 README.md、AGENTS.md、docs/small-k/HANDOFF.md、ROADMAP.md、DECISIONS.md，核对 main/当前工作分支与最新提交，复现最小验证，然后从 HANDOFF 的下一项任务继续。按项目规则完成可运行交付、真实测试、记录与提交。”

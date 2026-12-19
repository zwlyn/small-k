# 小K Pipecat 体验版 0.1.0

仅限成人、虚构/成人数据探索。不是可供儿童独立使用的产品。

- Windows x64 EXE 是自解包启动器，嵌入本仓库当前 Pipecat 源码及 uv。首次运行联网准备 Python 3.12 和 Python dependencies；安装缓存位于本机 LocalAppData/SmallKPreview。
- 启动器选 1（文本）或 2（本地语音+文本）。语音依赖可能较大；首次启动还需下载 SenseVoiceSmall 和 Kokoro 模型。失败可回到文本体验。建议耳机、默认输入输出设备。
- 打包时私有部署地址嵌入本地配置文件，不提交到公开仓库。界面固定使用指定 HTTPS OpenAI-compatible base URL，填写 API Key 后点「读取模型」或手工输入模型 ID。/v1/models 是可选发现接口；推理需要 streaming Chat Completions。自签 CA 使用 Windows 信任库或选择 PEM/CRT 文件，绝不关闭 TLS 校验。密钥不落盘、不会传给启动器。
- 挑选六类场景后启动会话。文本模式使用实际 Pipecat Pipeline、OpenAILLMService、Context。语音模式再启用 LocalAudioTransport、FunASR 和 Kokoro。停止会话关闭麦克风；清空显示不清空上下文，重启会话才重置。
- 六种场景是初步提示词导向体验，并非完整儿童技能；没有 Flows、长期记忆、自动情绪识别、监护控制或完整安全分类器。输出完整缓冲并执行基础规则门控（非生产安全保障）；会增加首音延迟。
- 运行数据不保存。原始音频在本地 ASR，识别后的文字和当前上下文会发送给指定模型服务；服务端处理及保留策略由使用者负责。

## 源码运行（已有合适 Python）
在仓库根目录按需安装：
- `uv pip install -e .`（文本）
- `uv pip install -e ".[funasr,kokoro,local]"`（语音）
- `python apps/small_k/preview/app.py` 或 `python apps/small_k/preview/app.py --voice`。

开发冒烟（虚构 OpenAI SSE 服务，实际 Pipecat pipeline）：`python tests/small_k/preview_smoke.py`。

Windows 打包：通过 `build_windows.py --uv-zip <uv Windows x64 ZIP> --uv-license-dir <uv licenses> --base-url <https-model-base> --output <exe>`，使用 Go 和 Python。未包含 Python 和模型权重，首次下载；不宣称完全离线。

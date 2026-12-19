"""Small-K Windows desktop preview. No chat or credential persistence."""
from __future__ import annotations

import asyncio
import queue
import sys
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from engine import BASE_URL, MODES, Session, fetch_model_ids

SAMPLES = {
    "日常聊天": "今天我看到一只小蜗牛。",
    "互动故事": "我们一起讲一只小鸭子的故事，我来选它去哪儿。",
    "语言启蒙": "苹果用英语怎么说？",
    "知识学习": "为什么天空会下雨？",
    "情绪表达": "我今天有点难过，不想说话。",
    "社交练习": "朋友不愿意让我一起玩积木，怎么办？",
}


class App:
    def __init__(self, root, voice_available=False):
        self.root = root
        self.voice_available = voice_available
        self.events = queue.Queue()
        self.loop = None
        self.session = None
        self.active = False
        self.ready = False
        self.busy = False
        self.fetching = False
        self.closed = False
        root.title("小K · Pipecat 体验版（成人测试）")
        root.geometry("960x710")
        root.minsize(760, 560)
        root.configure(bg="#f0f4f8")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f0f4f8")
        style.configure("TLabel", background="#f0f4f8", foreground="#20334a", font=("Microsoft YaHei UI", 10))
        style.configure("Title.TLabel", font=("Microsoft YaHei UI", 20, "bold"))
        style.configure("TButton", padding=6, font=("Microsoft YaHei UI", 10))
        style.configure("Accent.TButton", background="#176d69", foreground="white", padding=7)
        style.configure("TEntry", padding=5)
        body = ttk.Frame(root, padding=20)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="小K  ·  Pipecat", style="Title.TLabel").pack(anchor="w")
        ttk.Label(body, text="儿童陪伴 Agent 探索版 | 仅限成年人使用虚构或成人数据测试").pack(anchor="w", pady=(2, 12))

        cfg = ttk.Frame(body)
        cfg.pack(fill="x")
        cfg.columnconfigure(1, weight=1)
        ttk.Label(cfg, text="模型地址").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Label(cfg, text=BASE_URL).grid(row=0, column=1, sticky="w", padx=8)
        self.key = tk.StringVar()
        self.model = tk.StringVar()
        self.ca = tk.StringVar()
        self.mode = tk.StringVar(value="日常聊天")
        self.voice = tk.BooleanVar(value=voice_available)
        ttk.Label(cfg, text="API Key").grid(row=1, column=0, sticky="w", pady=4)
        self.key_entry = ttk.Entry(cfg, textvariable=self.key, show="•")
        self.key_entry.grid(row=1, column=1, sticky="ew", padx=8)
        self.fetch_button = ttk.Button(cfg, text="读取模型", command=self.fetch)
        self.fetch_button.grid(row=1, column=2, sticky="ew")
        ttk.Label(cfg, text="模型 ID").grid(row=2, column=0, sticky="w", pady=4)
        self.model_entry = ttk.Combobox(cfg, textvariable=self.model)
        self.model_entry.grid(row=2, column=1, sticky="ew", padx=8)
        ttk.Label(cfg, text="可手动输入").grid(row=2, column=2, sticky="w")
        ttk.Label(cfg, text="自签 CA（可选）").grid(row=3, column=0, sticky="w", pady=4)
        self.ca_entry = ttk.Entry(cfg, textvariable=self.ca)
        self.ca_entry.grid(row=3, column=1, sticky="ew", padx=8)
        self.ca_button = ttk.Button(cfg, text="选择 PEM/CRT", command=self.select_ca)
        self.ca_button.grid(row=3, column=2, sticky="ew")

        actions = ttk.Frame(body)
        actions.pack(fill="x", pady=(10, 8))
        self.mode_combo = ttk.Combobox(actions, textvariable=self.mode, values=tuple(MODES), state="readonly", width=12)
        self.mode_combo.pack(side="left")
        self.voice_box = ttk.Checkbutton(actions, text="本地语音", variable=self.voice)
        self.voice_box.pack(side="left", padx=10)
        if not voice_available:
            self.voice_box.state(["disabled"])
            ttk.Label(actions, text="语音依赖未安装").pack(side="left")
        self.start_button = ttk.Button(actions, text="启动会话", style="Accent.TButton", command=self.start)
        self.start_button.pack(side="left", padx=8)
        self.stop_button = ttk.Button(actions, text="停止会话 / 关闭麦克风", command=self.stop, state="disabled")
        self.stop_button.pack(side="left")
        ttk.Button(actions, text="清空显示", command=self.clear).pack(side="right")

        self.status = tk.StringVar(value="请填写 API Key 和模型 ID。读取模型可自动获取。")
        ttk.Label(body, textvariable=self.status, wraplength=870).pack(fill="x", pady=(0, 8))
        pane = ttk.Frame(body)
        pane.pack(fill="both", expand=True)
        self.chat = tk.Text(pane, font=("Microsoft YaHei UI", 12), wrap="word", bg="#ffffff",
                            fg="#20334a", relief="flat", padx=16, pady=15, state="disabled")
        scroll = ttk.Scrollbar(pane, orient="vertical", command=self.chat.yview)
        self.chat.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.chat.pack(side="left", fill="both", expand=True)
        self.chat.tag_config("user", foreground="#275587", spacing1=7, spacing3=7)
        self.chat.tag_config("assistant", foreground="#176d69", spacing1=7, spacing3=7)
        self.chat.tag_config("event", foreground="#64748b", font=("Microsoft YaHei UI", 10))
        entry = ttk.Frame(body)
        entry.pack(fill="x", pady=(10, 0))
        self.input = ttk.Entry(entry, font=("Microsoft YaHei UI", 11))
        self.input.pack(side="left", fill="x", expand=True)
        self.input.bind("<Return>", lambda _: self.send())
        self.sample_button = ttk.Button(entry, text="示例", command=self.sample)
        self.sample_button.pack(side="left", padx=6)
        self.send_button = ttk.Button(entry, text="发送", style="Accent.TButton", command=self.send, state="disabled")
        self.send_button.pack(side="left")
        ttk.Label(body, text="六个模式是提示词体验入口；未实现完整课程、长期记忆或儿童安全认证。").pack(anchor="w", pady=(7, 0))
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.after(60, self.poll)

    def select_ca(self):
        path = filedialog.askopenfilename(title="选择可信 CA 证书", filetypes=[("CA 证书", "*.pem *.crt *.cer"), ("全部文件", "*.*")])
        if path:
            self.ca.set(path)

    def post(self, kind, value):
        if not self.closed:
            self.events.put((kind, value))

    def safe_error(self, exc):
        # Provider errors may include secrets or raw user text. Show type and actionable advice only.
        name = type(exc).__name__
        return f"{name}：请检查 API 地址、Key、模型 ID、网络及 CA 证书；语音模式还需本地模型和音频设备。"

    def fetch(self):
        if self.active or self.fetching:
            return
        key, ca = self.key.get().strip(), self.ca.get().strip()
        if not key:
            self.status.set("请先输入 API Key。")
            return
        self.fetching = True
        self.fetch_button.configure(state="disabled")
        self.status.set("正在请求 /v1/models …")
        def task():
            try:
                self.post("models", asyncio.run(fetch_model_ids(BASE_URL, key, ca)))
            except Exception as exc:
                self.post("fetch_error", self.safe_error(exc))
        threading.Thread(target=task, daemon=True).start()

    def start(self):
        if self.active or self.fetching:
            return
        key, model = self.key.get().strip(), self.model.get().strip()
        if not key or not model:
            self.status.set("请填写 API Key 与模型 ID，或先读取模型。")
            return
        voice = bool(self.voice.get() and self.voice_available)
        if voice and not messagebox.askyesno("打开麦克风", "语音模式将持续读取默认麦克风；使用耳机避免回声。仅限成人测试。继续吗？"):
            return
        settings = dict(api_key=key, model=model, mode=self.mode.get(), voice=voice, ca_file=self.ca.get().strip())
        self.active = True
        self.ready = self.busy = False
        self.lock(True)
        self.status.set("初始化 Pipecat …")
        self.append("event", f"启动 {settings['mode']} · {'本地语音' if voice else '文字'} · {model}")
        def task():
            async def run():
                self.loop = asyncio.get_running_loop()
                self.session = Session(**settings, emit=self.post)
                await self.session.run()
            try:
                asyncio.run(run())
            except Exception as exc:
                self.post("error", self.safe_error(exc))
            finally:
                self.loop = self.session = None
                self.post("closed", "会话已结束，麦克风已关闭")
        threading.Thread(target=task, daemon=True).start()

    def lock(self, active):
        for w in (self.start_button, self.fetch_button, self.key_entry, self.model_entry, self.ca_entry, self.ca_button):
            w.configure(state="disabled" if active else "normal")
        self.mode_combo.configure(state="disabled" if active else "readonly")
        self.stop_button.configure(state="normal" if active else "disabled")
        if self.voice_available:
            self.voice_box.configure(state="disabled" if active else "normal")
        self.send_button.configure(state="disabled")

    def stop(self):
        # Stop cancels the whole session, including microphone capture.
        self.ready = False
        self.send_button.configure(state="disabled")
        self.stop_button.configure(state="disabled")
        self.status.set("正在取消会话并关闭麦克风 …")
        if self.loop and self.session:
            asyncio.run_coroutine_threadsafe(self.session.stop(), self.loop)
        # If still downloading/init, close the window to terminate the preview process.

    def sample(self):
        self.input.delete(0, "end")
        self.input.insert(0, SAMPLES[self.mode.get()])

    def send(self):
        text = self.input.get().strip()
        if not text or not self.ready or self.busy or not self.loop or not self.session:
            return
        self.input.delete(0, "end")
        self.append("user", text)
        self.busy = True
        self.send_button.configure(state="disabled")
        future = asyncio.run_coroutine_threadsafe(self.session.send(text), self.loop)
        def done(f):
            if f.cancelled() or f.exception():
                self.post("error", "消息未发送，请重新启动会话。")
        future.add_done_callback(done)

    def append(self, kind, value):
        self.chat.configure(state="normal")
        prefix = {"user": "你", "assistant": "小K", "event": "系统"}.get(kind, "系统")
        self.chat.insert("end", f"{prefix}：{value}\n\n", kind if kind in ("user", "assistant") else "event")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def clear(self):
        self.chat.configure(state="normal")
        self.chat.delete("1.0", "end")
        self.chat.configure(state="disabled")
        self.status.set("仅清空显示；停止会话后再次启动会建立全新上下文。")

    def poll(self):
        while True:
            try:
                kind, value = self.events.get_nowait()
            except queue.Empty:
                break
            if kind in ("models", "fetch_error"):
                self.fetching = False
                self.fetch_button.configure(state="normal" if not self.active else "disabled")
            if kind == "models":
                self.model_entry.configure(values=value)
                if value:
                    self.model.set(value[0])
                self.status.set(f"已读取 {len(value)} 个模型，选择模型后启动。")
            elif kind == "fetch_error":
                self.status.set(value)
            elif kind == "ready":
                self.ready = True
                self.status.set(value)
                self.send_button.configure(state="normal")
            elif kind == "thinking":
                self.busy = True
                self.send_button.configure(state="disabled")
                self.status.set(value)
            elif kind in ("user", "assistant", "event"):
                self.append(kind, value)
                if kind == "assistant":
                    self.status.set("回复已生成" + ("，正在合成/播放语音" if self.voice.get() else "，等待当前轮次完成"))
            elif kind == "turn_done":
                self.busy = False
                self.status.set(value)
                if self.ready:
                    self.send_button.configure(state="normal")
            elif kind == "error":
                self.busy = False
                self.append("event", value)
                self.status.set(value)
                if self.ready:
                    self.send_button.configure(state="normal")
            elif kind == "closed":
                self.ready = self.active = self.busy = False
                self.lock(False)
                self.status.set(value)
        if not self.closed:
            self.root.after(60, self.poll)

    def close(self):
        self.stop()
        self.closed = True
        self.key.set("")
        self.root.destroy()


if __name__ == "__main__":
    win = tk.Tk()
    App(win, voice_available="--voice" in sys.argv)
    win.mainloop()

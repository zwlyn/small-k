"""Run a real Pipecat text pipeline against synthetic local SSE responses."""
import asyncio
import json
import sys
from pathlib import Path

from aiohttp import web

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "apps/small_k/preview"))
from engine import Session, fetch_model_ids, safe_output, SAFE_FALLBACK

async def main():
    seen = []
    async def models(request):
        assert request.headers["Authorization"] == "Bearer synthetic-test-key"
        return web.json_response({"object": "list", "data": [{"id": "test-model", "object": "model", "created": 1, "owned_by": "test"}]})

    async def chat(request):
        assert request.headers["Authorization"] == "Bearer synthetic-test-key"
        data = await request.json()
        seen.append(data)
        content = ["你好，", "我们一起聊天吧！"] if len(seen)==1 else ["<think>不应展示</think>"]
        stream = web.StreamResponse(headers={"Content-Type": "text/event-stream"})
        await stream.prepare(request)
        for text in content:
            payload = {"id": "id", "object": "chat.completion.chunk", "created": 1,
                       "model": "test-model", "choices": [{"index":0, "delta":{"content":text}, "finish_reason":None}]}
            await stream.write(("data: " + json.dumps(payload, ensure_ascii=False) + "\n\n").encode())
        end = {"id":"id", "object":"chat.completion.chunk", "created":1, "model":"test-model",
               "choices":[{"index":0, "delta":{}, "finish_reason":"stop"}]}
        await stream.write(("data: " + json.dumps(end) + "\n\ndata: [DONE]\n\n").encode())
        await stream.write_eof()
        return stream

    app = web.Application()
    app.router.add_get("/v1/models", models)
    app.router.add_post("/v1/chat/completions", chat)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 18761)
    await site.start()
    base = "http://127.0.0.1:18761/v1"
    assert await fetch_model_ids(base, "synthetic-test-key") == ["test-model"]
    replies = asyncio.Queue()
    def emit(kind, value):
        print(kind, value, flush=True)
        if kind == "assistant":
            replies.put_nowait(value)
    session = Session(base_url=base, api_key="synthetic-test-key", model="test-model",
                      mode="日常聊天", emit=emit)
    task = asyncio.create_task(session.run())
    try:
        await asyncio.wait_for(session.ready.wait(), 20)
        await session.send("你好")
        assert await asyncio.wait_for(replies.get(), 20) == "你好，我们一起聊天吧！"
        assert safe_output("<think>private</think>")[0] == SAFE_FALLBACK
        await asyncio.sleep(.3)
        await session.send("继续")
        assert await asyncio.wait_for(replies.get(), 20) == SAFE_FALLBACK
        messages = seen[1]["messages"]
        assert any(m.get("role") == "assistant" and "一起聊天" in str(m.get("content")) for m in messages), messages
        assert any(m.get("role") == "user" and "你好" in str(m.get("content")) for m in messages)
        print("PASS: model discovery, real Pipecat SSE pipeline, multi-turn context, output gate")
    finally:
        await session.stop()
        await asyncio.wait_for(task, 15)
        await runner.cleanup()

if __name__ == "__main__":
    asyncio.run(main())

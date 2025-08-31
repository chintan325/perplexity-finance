from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from .routers import panels
from .db import init_db
import os, redis.asyncio as aioredis

app = FastAPI(title="Perplexity Finance API", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
async def startup():
    await init_db()
    app.state.redis = aioredis.from_url(os.getenv("REDIS_URL", "redis://redis:6379/0"))

app.include_router(panels.router, prefix="/panels", tags=["panels"])

@app.get("/health")
async def health():
    return {"ok": True}

@app.websocket("/ws")
async def ws(ws: WebSocket):
    await ws.accept()
    pubsub = app.state.redis.pubsub()
    await pubsub.subscribe("panels:latest")
    await ws.send_json({"type": "welcome", "msg": "live feed connected"})
    try:
        async for msg in pubsub.listen():
            if msg and msg.get('type') == 'message':
                await ws.send_json({"type": "panels", "payload": msg.get('data').decode('utf-8')})
    except WebSocketDisconnect:
        pass
    finally:
        await pubsub.unsubscribe("panels:latest")
        await pubsub.close()

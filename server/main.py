# server/main.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from server.protocol.pack import pack
from server.protocol.types import PROTOCOL_VERSION
from server.state.factory import make_initial_state
from server.tick.control import start_tick, stop_tick
from server.handlers.router import handle_raw

app = FastAPI()


# ---- HEALTH ----
@app.get("/health")
def health():
    return {"status": "ok"}


# ---- WEBSOCKET ----
@app.websocket("/ws")
async def ws_endpoint(ws: WebSocket):
    await ws.accept()

    # состояние одной сессии
    ctx = make_initial_state()

    # приветствие
    await ws.send_text(pack("S_WELCOME", {
        "protocolVersion": PROTOCOL_VERSION
    }))

    # запуск серверного тика
    tick_task = start_tick(ws, ctx)

    try:
        while True:
            raw = await ws.receive_text()
            await handle_raw(ws, ctx, raw)

    except WebSocketDisconnect:
        pass

    except Exception as e:
        # логируем, но даём корректно закрыться
        print("WS ERROR:", repr(e))

    finally:
        stop_tick(tick_task)

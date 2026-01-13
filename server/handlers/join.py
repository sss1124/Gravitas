# server/handlers/join.py
from server.protocol.pack import pack


async def handle_join(ws, ctx, payload):
    name = str(payload.get("name", "")).strip()

    if not name:
        await ws.send_text(pack("S_ERROR", {
            "code": "EMPTY_NAME",
        }))
        return

    ctx.player_name = name

    await ws.send_text(pack("S_JOIN_OK", {
        "name": name,
    }))

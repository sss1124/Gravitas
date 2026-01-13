# server/handlers/input.py
from server.protocol.pack import pack


async def handle_input(ws, ctx, payload):
    li = ctx.last_input

    try:
        li["thrust"] = float(payload.get("thrust", 0.0))
    except Exception:
        li["thrust"] = 0.0

    try:
        li["turn"] = float(payload.get("turn", 0.0))
    except Exception:
        li["turn"] = 0.0

    li["brake"] = bool(payload.get("brake", False))

    await ws.send_text(pack("S_INPUT_OK", {
        "thrust": li["thrust"],
        "turn": li["turn"],
        "brake": li["brake"],
    }))

# server/handlers/combat.py
from server.protocol.pack import pack


async def handle_shoot(ws, ctx, payload):
    ship = ctx.ship

    if ship.get("docked"):
        await ws.send_text(pack("S_ERROR", {
            "code": "CANNOT_SHOOT_DOCKED",
        }))
        return

    # только ставим намерение
    ctx.flags["shoot"] = True

    await ws.send_text(pack("S_SHOOT_QUEUED", {}))

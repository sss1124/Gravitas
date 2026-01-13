# server/handlers/dock.py
from server.protocol.pack import pack


DOCK_MARGIN = 30.0  # дополнительный радиус для докинга


async def handle_dock(ws, ctx, payload):
    ship = ctx.ship
    planet = ctx.planet

    dx = ship["x"] - planet["x"]
    dy = ship["y"] - planet["y"]
    dist2 = dx * dx + dy * dy
    can2 = (planet["r"] + DOCK_MARGIN) ** 2

    if dist2 > can2:
        await ws.send_text(pack("S_ERROR", {"code": "TOO_FAR_TO_DOCK"}))
        return

    ship["docked"] = True
    ship["vx"] = 0.0
    ship["vy"] = 0.0
    ship["omega"] = 0.0

    await ws.send_text(pack("S_DOCK_OK", {"docked": True}))


async def handle_undock(ws, ctx, payload):
    ctx.ship["docked"] = False
    await ws.send_text(pack("S_UNDOCK_OK", {"docked": False}))

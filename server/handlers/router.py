# server/handlers/router.py
from __future__ import annotations

import json
from typing import Callable, Dict

from server.protocol.pack import pack

from .hello import handle_hello
from .join import handle_join
from .input import handle_input
from .dock import handle_dock, handle_undock
from .combat import handle_shoot


HANDLERS: Dict[str, Callable] = {
    "C_HELLO": handle_hello,
    "C_JOIN": handle_join,
    "C_INPUT": handle_input,
    "C_DOCK": handle_dock,
    "C_UNDOCK": handle_undock,
    "C_SHOOT": handle_shoot,
}


async def handle_raw(ws, ctx, raw: str) -> None:
    try:
        msg = json.loads(raw)
    except Exception:
        await ws.send_text(pack("S_ERROR", {"code": "BAD_JSON"}))
        return

    mtype = msg.get("type")
    payload = msg.get("payload") or {}

    handler = HANDLERS.get(mtype)
    if not handler:
        await ws.send_text(pack("S_ERROR", {"code": "UNKNOWN_TYPE", "type": mtype}))
        return

    await handler(ws, ctx, payload)

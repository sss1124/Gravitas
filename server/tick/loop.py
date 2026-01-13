# server/tick/loop.py
from __future__ import annotations

import asyncio
import time
from starlette.websockets import WebSocketDisconnect

from server.protocol.pack import pack
from server.state.snapshot import snapshot

from server.systems.movement import update_movement
from server.systems.combat import update_combat, update_bullets
from server.systems.spawn import update_spawn, update_meteors
from server.systems.docking import update_docking
from server.systems.economy import handle_destroyed_meteors


async def tick_loop(ws, ctx, stop_event: asyncio.Event):
    """
    ЕДИНСТВЕННЫЙ серверный tick.
    ВАЖНО:
    - здесь НЕТ логики движения
    - здесь НЕТ логики боя
    - здесь НЕТ математики
    - только вызовы систем
    """

    tick_seq = 0
    period = 1.0 / float(ctx.tps)

    last_time = time.perf_counter()

    while not stop_event.is_set():
        now = time.perf_counter()
        elapsed = now - last_time
        last_time = now

        # ===== SYSTEMS UPDATE =====
        update_movement(ctx)
        update_combat(ctx)
        update_bullets(ctx)
        update_spawn(ctx)
        update_meteors(ctx)
        can_dock = update_docking(ctx)
        handle_destroyed_meteors(ctx)

        # ===== SEND STATE =====
        tick_seq += 1
        payload = snapshot(ctx, tick_seq, can_dock)

        try:
            await ws.send_text(pack("S_STATE", payload))
        except WebSocketDisconnect:
            stop_event.set()
            break
        except Exception:
            stop_event.set()
            break

        # ===== TPS CONTROL =====
        sleep_for = max(0.0, period - elapsed)
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=sleep_for)
        except asyncio.TimeoutError:
            pass

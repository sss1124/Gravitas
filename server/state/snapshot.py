# server/state/snapshot.py
from __future__ import annotations

from typing import Any, Dict
from .ctx import Ctx


def snapshot(ctx: Ctx, tick_seq: int, can_dock: bool) -> Dict[str, Any]:
    """
    Формирует состояние мира для отправки клиенту (S_STATE).
    Никакой логики — только сбор данных.
    """
    return {
        "tickSeq": tick_seq,
        "canDock": can_dock,

        "planet": ctx.planet,
        "ship": ctx.ship,

        "meteors": ctx.meteors,
        "bullets": ctx.bullets,

        "inventory": ctx.inventory,
    }

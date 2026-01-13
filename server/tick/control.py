# server/tick/control.py
from __future__ import annotations

import asyncio
from typing import Optional

from .loop import tick_loop


def start_tick(ws, ctx) -> asyncio.Task:
    """
    Запускает tick-loop в фоне.
    Возвращает asyncio.Task, которую можно остановить.
    """
    stop_event = asyncio.Event()
    task = asyncio.create_task(tick_loop(ws, ctx, stop_event))
    task._stop_event = stop_event  # привязываем для stop_tick
    return task


def stop_tick(task: Optional[asyncio.Task]) -> None:
    """
    Корректно останавливает tick-loop.
    """
    if not task:
        return

    stop_event = getattr(task, "_stop_event", None)
    if stop_event:
        stop_event.set()

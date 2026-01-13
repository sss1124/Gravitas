# server/utils/time.py
from __future__ import annotations

import time


def now() -> float:
    """
    Текущее время в секундах (монотонное).
    Использовать для кулдаунов и таймеров.
    """
    return time.perf_counter()


def elapsed(since: float) -> float:
    """
    Сколько секунд прошло с момента `since`.
    """
    return time.perf_counter() - since


def ready(since: float, interval: float) -> bool:
    """
    Проверка кулдауна / интервала.
    True, если прошло >= interval секунд.
    """
    return (time.perf_counter() - since) >= interval

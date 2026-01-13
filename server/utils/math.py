# server/utils/math.py
from __future__ import annotations

import math
from typing import Tuple


def clamp(x: float, lo: float, hi: float) -> float:
    return lo if x < lo else hi if x > hi else x


def dist2(x1: float, y1: float, x2: float, y2: float) -> float:
    dx = x1 - x2
    dy = y1 - y2
    return dx * dx + dy * dy


def length(x: float, y: float) -> float:
    return math.hypot(x, y)


def normalize(x: float, y: float) -> Tuple[float, float]:
    l = math.hypot(x, y)
    if l == 0:
        return 0.0, 0.0
    return x / l, y / l


def angle_to_vec(angle: float) -> Tuple[float, float]:
    return math.cos(angle), math.sin(angle)


def vec_to_angle(x: float, y: float) -> float:
    return math.atan2(y, x)

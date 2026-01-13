# server/systems/spawn.py
from __future__ import annotations

import math
import random
import time


# --- tuning (потом в config/constants.py) ---
SPAWN_INTERVAL = 2.5       # секунды между спавнами
SPAWN_RADIUS = 600.0       # радиус появления от центра
METEOR_RADIUS = 18.0
METEOR_SPEED = 40.0


def spawn_meteor(ctx) -> None:
    """
    Создаёт один метеор и кладёт в ctx.meteors.
    """
    ctx.meteor_seq += 1

    angle = random.uniform(0, math.tau)
    dist = SPAWN_RADIUS

    x = math.cos(angle) * dist
    y = math.sin(angle) * dist

    vx = -math.cos(angle) * METEOR_SPEED
    vy = -math.sin(angle) * METEOR_SPEED

    meteor = {
        "id": f"M{ctx.meteor_seq}",
        "x": x,
        "y": y,
        "vx": vx,
        "vy": vy,
        "r": METEOR_RADIUS,
        "hp": 30.0,
    }

    ctx.meteors.append(meteor)


def update_meteors(ctx) -> None:
    """
    Обновляет движение метеоров.
    """
    dt = ctx.dt
    alive = []

    for m in ctx.meteors:
        m["x"] += m["vx"] * dt
        m["y"] += m["vy"] * dt

        if m["hp"] > 0:
            alive.append(m)

    ctx.meteors = alive


def update_spawn(ctx) -> None:
    """
    Контролирует таймер спавна и создаёт новые метеоры.
    """
    now = time.perf_counter()

    if now - ctx.last_spawn < SPAWN_INTERVAL:
        return

    ctx.last_spawn = now
    spawn_meteor(ctx)

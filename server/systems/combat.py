# server/systems/combat.py
from __future__ import annotations

import math
import time


# --- tuning (потом в config/constants.py) ---
SHOT_COOLDOWN = 0.25      # секунды
BULLET_SPEED = 420.0
BULLET_RADIUS = 3.0
ENERGY_COST = 5.0


def update_combat(ctx) -> None:
    """
    Обрабатывает стрельбу.
    - читает ctx.flags["shoot"]
    - проверяет кулдаун и энергию
    - создаёт пулю
    """
    if not ctx.flags.get("shoot"):
        return

    ship = ctx.ship
    now = time.perf_counter()

    # кулдаун
    if now - ctx.last_shot < SHOT_COOLDOWN:
        ctx.flags["shoot"] = False
        return

    # энергия
    if ship["energy"] < ENERGY_COST:
        ctx.flags["shoot"] = False
        return

    # направление по rot
    rot = ship["rot"]
    dx = math.cos(rot)
    dy = math.sin(rot)

    # создать пулю
    ctx.bullet_seq += 1
    bullet = {
        "id": f"B{ctx.bullet_seq}",
        "x": ship["x"] + dx * 20.0,
        "y": ship["y"] + dy * 20.0,
        "vx": dx * BULLET_SPEED,
        "vy": dy * BULLET_SPEED,
        "r": BULLET_RADIUS,
        "life": 2.0,  # секунды
    }
    ctx.bullets.append(bullet)

    # расход энергии и таймер
    ship["energy"] -= ENERGY_COST
    ctx.last_shot = now

    # флаг потреблён
    ctx.flags["shoot"] = False


def update_bullets(ctx) -> None:
    """
    Обновляет полёт пуль и удаляет мёртвые.
    Вызывается каждый tick.
    """
    dt = ctx.dt
    alive = []

    for b in ctx.bullets:
        b["x"] += b["vx"] * dt
        b["y"] += b["vy"] * dt
        b["life"] -= dt

        if b["life"] > 0:
            alive.append(b)

    ctx.bullets = alive

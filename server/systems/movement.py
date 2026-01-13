# server/systems/movement.py
from __future__ import annotations
import math

THRUST_FORCE = 200.0
TURN_SPEED = 2.5
BRAKE_FACTOR = 0.85


def update_movement(ctx) -> None:
    # ✅ ПРАВИЛЬНО: ctx существует ТОЛЬКО здесь
    print("MOVEMENT SYSTEM ACTIVE", ctx.ship["rot"])

    ship = ctx.ship
    li = ctx.last_input
    dt = ctx.dt

    if ship.get("docked"):
        return

    thrust = float(li.get("thrust", 0.0))
    turn = float(li.get("turn", 0.0))
    brake = bool(li.get("brake", False))

    # rotation
    ship["rot"] += turn * TURN_SPEED * dt

    # thrust along heading
    if thrust != 0.0:
        dx = math.cos(ship["rot"])
        dy = math.sin(ship["rot"])
        ship["vx"] += dx * thrust * THRUST_FORCE * dt
        ship["vy"] += dy * thrust * THRUST_FORCE * dt

    # brake
    if brake:
        ship["vx"] *= BRAKE_FACTOR
        ship["vy"] *= BRAKE_FACTOR

    # integrate
    ship["x"] += ship["vx"] * dt
    ship["y"] += ship["vy"] * dt

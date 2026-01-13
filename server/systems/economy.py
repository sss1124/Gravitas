# server/systems/economy.py
from __future__ import annotations


# --- tuning (потом в config/constants.py) ---
ORE_REWARD = 1
SCRAP_REWARD = 2


def apply_loot(ctx, meteor) -> None:
    """
    Начисляет лут за уничтоженный метеор.
    """
    inv = ctx.inventory

    inv["ore"] = inv.get("ore", 0) + ORE_REWARD
    inv["scrap"] = inv.get("scrap", 0) + SCRAP_REWARD


def handle_destroyed_meteors(ctx) -> None:
    """
    Проверяет метеоры с hp <= 0,
    начисляет лут и удаляет их из мира.
    """
    alive = []

    for m in ctx.meteors:
        if m["hp"] <= 0:
            apply_loot(ctx, m)
        else:
            alive.append(m)

    ctx.meteors = alive

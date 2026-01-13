# server/systems/docking.py
from __future__ import annotations


# тюнинг (потом в config/constants.py)
DOCK_MARGIN = 30.0


def can_dock(ctx) -> bool:
    """
    Проверяет, может ли корабль доковаться к планете.
    Чистая функция: ничего не мутирует.
    """
    ship = ctx.ship
    planet = ctx.planet

    dx = ship["x"] - planet["x"]
    dy = ship["y"] - planet["y"]

    dist2 = dx * dx + dy * dy
    limit2 = (planet["r"] + DOCK_MARGIN) ** 2

    return dist2 <= limit2


def apply_docking(ctx) -> None:
    """
    Применяет эффекты докинга.
    Вызывается, когда ship["docked"] == True.
    """
    ship = ctx.ship

    ship["vx"] = 0.0
    ship["vy"] = 0.0
    ship["omega"] = 0.0


def update_docking(ctx) -> bool:
    """
    Обновляет систему докинга.
    Возвращает can_dock (для snapshot / HUD).
    """
    dockable = can_dock(ctx)

    if ctx.ship.get("docked"):
        apply_docking(ctx)

    return dockable

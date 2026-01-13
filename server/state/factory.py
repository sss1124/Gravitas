# server/state/factory.py
from __future__ import annotations

from .ctx import Ctx


def make_initial_state(
    protocol_version: int = 1,
    tps: int = 20,
) -> Ctx:
    dt = 1.0 / float(tps)

    planet = {
        "id": "P1",
        "x": 0.0,
        "y": 0.0,
        "r": 120.0,
    }

    ship = {
        "id": "S1",
        "x": 200.0,
        "y": 0.0,
        "vx": 0.0,
        "vy": 0.0,
        "rot": 0.0,
        "omega": 0.0,
        "hp": 100.0,
        "hpMax": 100.0,
        "energy": 100.0,
        "energyMax": 100.0,
        "docked": False,
    }

    return Ctx(
        protocol_version=protocol_version,
        tps=tps,
        dt=dt,

        player_name=None,

        last_input={
            "thrust": 0.0,
            "turn": 0.0,
            "brake": False,
        },

        planet=planet,
        ship=ship,

        meteors=[],
        bullets=[],

        inventory={
            "ore": 0,
            "scrap": 0,
        },

        flags={
            "shoot": False,
        },

        meteor_seq=0,
        bullet_seq=0,
        last_spawn=0.0,
        last_shot=0.0,
    )

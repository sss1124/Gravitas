# server/state/ctx.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class Ctx:
    # --- protocol / timing ---
    protocol_version: int
    tps: int
    dt: float

    # --- session ---
    player_name: str | None

    # --- input ---
    last_input: Dict[str, Any]  # {thrust, turn, brake}

    # --- world ---
    planet: Dict[str, Any]      # {id, x, y, r}
    ship: Dict[str, Any]        # {id, x, y, vx, vy, rot, omega, hp, energy, docked}

    meteors: List[Dict[str, Any]]
    bullets: List[Dict[str, Any]]

    # --- economy ---
    inventory: Dict[str, int]

    # --- flags / timers / seq ---
    flags: Dict[str, bool]      # {shoot}
    meteor_seq: int
    bullet_seq: int
    last_spawn: float
    last_shot: float

from __future__ import annotations

import math
from enum import Enum

from .provably_fair import RNGOptions, floats_generator

KENO_GAME_TILES_COUNT = 40
KENO_GAME_TILES_HIT_COUNT = 10


class KenoRisk(str, Enum):
    CLASSIC = "Classic"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


def calculate_keno_hit_positions(options: RNGOptions) -> list[int]:
    floats_rng = floats_generator(options)
    remaining_positions = list(range(1, KENO_GAME_TILES_COUNT + 1))
    hits = []

    for index in range(KENO_GAME_TILES_HIT_COUNT):
        float_value = next(floats_rng)
        relative_position = math.floor(float_value * (KENO_GAME_TILES_COUNT - index))
        hits.append(remaining_positions.pop(relative_position))

    return sorted(hits)

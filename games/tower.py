from __future__ import annotations

import math
from enum import Enum

from .provably_fair import RNGOptions, floats_generator


class TowerDifficulty(str, Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"


class TowerTile(int, Enum):
    SKULL = 0
    COIN = 1


TOWER_DIFFICULTIES_CONFIG = {
    TowerDifficulty.EASY: {"columns": 4, "coins": 3},
    TowerDifficulty.MEDIUM: {"columns": 4, "coins": 2},
    TowerDifficulty.HARD: {"columns": 4, "coins": 1},
}


def calculate_tower_levels(options: RNGOptions, difficulty: TowerDifficulty, levels: int) -> list[list[TowerTile]]:
    difficulty_config = TOWER_DIFFICULTIES_CONFIG[difficulty]
    floats_rng = floats_generator(options)
    tower_levels = []

    for _ in range(levels):
        level = [TowerTile.SKULL] * difficulty_config["columns"]
        remaining_indices = list(range(difficulty_config["columns"]))

        for _ in range(difficulty_config["coins"]):
            float_value = next(floats_rng)
            relative_index = math.floor(float_value * len(remaining_indices))
            absolute_index = remaining_indices.pop(relative_index)
            level[absolute_index] = TowerTile.COIN

        tower_levels.append(level)

    return tower_levels

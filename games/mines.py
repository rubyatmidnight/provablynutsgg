from __future__ import annotations

import math

from .provably_fair import RNGOptions, floats_generator

MINES_GAME_TILES_COUNT = 25


def calculate_mines_positions(options: RNGOptions, mines: int) -> list[int]:
    floats_rng = floats_generator(options)
    remaining_positions = list(range(MINES_GAME_TILES_COUNT))
    positions = []

    for index in range(mines):
        float_value = next(floats_rng)
        relative_position = math.floor(float_value * (MINES_GAME_TILES_COUNT - index))
        positions.append(remaining_positions.pop(relative_position))

    return sorted(positions)

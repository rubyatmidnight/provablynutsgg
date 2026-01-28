from __future__ import annotations

import math
from enum import Enum

from .provably_fair import RNGOptions, floats_generator


class ChickenDifficultySlice(int, Enum):
    EASY = 1
    MEDIUM = 3
    HARD = 5
    EXPERT = 10


def chicken_random_shuffle(floats_arr: list[float]) -> list[int]:
    death_point_arr = list(range(1, 21))
    for i in range(len(death_point_arr) - 1, 0, -1):
        j = math.floor(floats_arr[i] * (i + 1))
        death_point_arr[i], death_point_arr[j] = death_point_arr[j], death_point_arr[i]
    return death_point_arr


def calculate_chicken_death_point(options: RNGOptions, difficulty_slice: ChickenDifficultySlice) -> int:
    floats = floats_generator(options)
    floats_arr = [next(floats) for _ in range(20)]
    shuffled_arr = chicken_random_shuffle(floats_arr)
    sliced_arr = shuffled_arr[: int(difficulty_slice)]
    return min(sliced_arr)

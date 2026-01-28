from __future__ import annotations

import math
from enum import Enum

from .provably_fair import RNGOptions, floats_generator


class RouletteColor(str, Enum):
    GREEN = "green"
    RED = "red"
    BLACK = "black"


ROULETTE_NUMBERS = tuple(range(38))


def calculate_roulette_result(options: RNGOptions) -> int:
    float_value = next(floats_generator(options))
    return math.floor(float_value * 37)


def roulette_result_to_color(result: int) -> RouletteColor:
    if result == 0:
        return RouletteColor.GREEN
    if 1 <= result <= 10 or 19 <= result <= 28:
        return RouletteColor.BLACK if result % 2 == 0 else RouletteColor.RED
    if 11 <= result <= 18 or 29 <= result <= 36:
        return RouletteColor.RED if result % 2 == 0 else RouletteColor.BLACK
    return RouletteColor.BLACK

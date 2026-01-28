from __future__ import annotations

import math

from .provably_fair import RNGOptions, floats_generator


def calculate_dice_roll(rng_options: RNGOptions) -> float:
    float_value = next(floats_generator(rng_options))
    return math.floor(float_value * 10001) / 100

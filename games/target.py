from __future__ import annotations

import math

from .provably_fair import RNGOptions, floats_generator


def calculate_target_result(options: RNGOptions, house_edge: float = 0.02) -> float:
    float_value = next(floats_generator(options))
    m = 100_000_000
    n = math.floor(float_value * m) + 1
    crash_point = max((m / n) * (1 - house_edge), 1)
    return math.floor(crash_point * 100) / 100

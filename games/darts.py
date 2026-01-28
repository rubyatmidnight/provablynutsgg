from __future__ import annotations

import math

from .provably_fair import RNGOptions, floats_generator


def calculate_dart_throw(options: RNGOptions) -> dict[str, float]:
    floats = floats_generator(options)
    distance = math.sqrt(next(floats)) * 0.5
    rotation = next(floats)
    return {"distance": distance, "rotation": rotation}

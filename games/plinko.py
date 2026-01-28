from __future__ import annotations

import math
from enum import Enum

from .provably_fair import RNGOptions, floats_generator


class PlinkoBallMove(str, Enum):
    LEFT = "left"
    RIGHT = "right"


class PlinkoRisk(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


def calculate_plinko_ball_path(options: RNGOptions, rows: int) -> list[PlinkoBallMove]:
    floats_rng = floats_generator(options)
    path = []

    for _ in range(rows):
        float_value = next(floats_rng)
        move_value = math.floor(float_value * 2)
        path.append(PlinkoBallMove.LEFT if move_value == 0 else PlinkoBallMove.RIGHT)

    return path


def get_plinko_multipliers_table(risk: PlinkoRisk, rows: int) -> list[float]:
    rows_to_multipliers = {
        8: {
            PlinkoRisk.LOW: [5.8, 2.1, 1.1, 0.95, 0.5, 0.95, 1.1, 2.1, 5.8],
            PlinkoRisk.MEDIUM: [13, 3, 1.29, 0.68, 0.37, 0.68, 1.29, 3, 13],
            PlinkoRisk.HIGH: [29, 4, 1.5, 0.27, 0.17, 0.27, 1.5, 4, 29],
        },
        9: {
            PlinkoRisk.LOW: [7, 2, 1.6, 0.95, 0.68, 0.68, 0.95, 1.6, 2, 7],
            PlinkoRisk.MEDIUM: [19, 4, 1.7, 0.88, 0.46, 0.46, 0.88, 1.7, 4, 19],
            PlinkoRisk.HIGH: [44, 7, 2, 0.57, 0.17, 0.17, 0.57, 2, 7, 44],
        },
        10: {
            PlinkoRisk.LOW: [9, 3, 1.4, 1.1, 0.95, 0.5, 0.95, 1.1, 1.4, 3, 9],
            PlinkoRisk.MEDIUM: [23, 5, 2, 1.4, 0.59, 0.33, 0.59, 1.4, 2, 5, 23],
            PlinkoRisk.HIGH: [77, 10, 3, 0.9, 0.25, 0.19, 0.25, 0.9, 3, 10, 77],
        },
        11: {
            PlinkoRisk.LOW: [9, 3, 1.9, 1.3, 0.95, 0.69, 0.69, 0.95, 1.3, 1.9, 3, 9],
            PlinkoRisk.MEDIUM: [26, 6, 3, 1.8, 0.63, 0.5, 0.5, 0.63, 1.8, 3, 6, 26],
            PlinkoRisk.HIGH: [122, 14.2, 5.2, 1.4, 0.32, 0.2, 0.2, 0.32, 1.4, 5.2, 14.2, 122],
        },
        12: {
            PlinkoRisk.LOW: [11, 3, 1.6, 1.4, 1.1, 0.97, 0.46, 0.97, 1.1, 1.4, 1.6, 3, 11],
            PlinkoRisk.MEDIUM: [34, 11, 4, 2, 1.1, 0.54, 0.31, 0.54, 1.1, 2, 4, 11, 34],
            PlinkoRisk.HIGH: [174, 24, 8.1, 2, 0.7, 0.18, 0.13, 0.18, 0.7, 2, 8.1, 24, 174],
        },
        13: {
            PlinkoRisk.LOW: [8.4, 4, 3, 1.9, 1.25, 0.78, 0.72, 0.72, 0.78, 1.25, 1.9, 3, 4, 8.4],
            PlinkoRisk.MEDIUM: [44, 14, 6, 3, 1.3, 0.69, 0.35, 0.35, 0.69, 1.3, 3, 6, 14, 44],
            PlinkoRisk.HIGH: [274, 37, 11, 4, 1, 0.2, 0.14, 0.14, 0.2, 1, 4, 11, 37, 274],
        },
        14: {
            PlinkoRisk.LOW: [22, 4, 1.9, 1.4, 1.3, 1.1, 0.95, 0.48, 0.95, 1.1, 1.3, 1.4, 1.9, 4, 22],
            PlinkoRisk.MEDIUM: [60, 16, 7.2, 4, 2, 1, 0.4, 0.2, 0.4, 1, 2, 4, 7.2, 16, 60],
            PlinkoRisk.HIGH: [429, 56, 18, 5, 1.9, 0.3, 0.17, 0.15, 0.17, 0.3, 1.9, 5, 18, 56, 429],
        },
        15: {
            PlinkoRisk.LOW: [16, 8, 3, 2.15, 1.2, 1.1, 1, 0.7, 0.7, 1, 1.1, 1.2, 2.15, 3, 8, 16],
            PlinkoRisk.MEDIUM: [96, 18, 11, 5, 3, 1.3, 0.47, 0.27, 0.27, 0.47, 1.3, 3, 5, 11, 18, 96],
            PlinkoRisk.HIGH: [643, 83, 27, 8, 3, 0.5, 0.18, 0.16, 0.16, 0.18, 0.5, 3, 8, 27, 83, 643],
        },
        16: {
            PlinkoRisk.LOW: [18, 6, 1.8, 1.4, 1.3, 1.2, 1.1, 0.99, 0.45, 0.99, 1.1, 1.2, 1.3, 1.4, 1.8, 6, 18],
            PlinkoRisk.MEDIUM: [120, 41, 10.3, 5.3, 2.75, 1.3, 1.2, 0.4, 0.3, 0.4, 1.2, 1.3, 2.75, 5.3, 10.3, 41, 120],
            PlinkoRisk.HIGH: [1100, 146, 30.3, 10.5, 2.7, 2, 0.2, 0.2, 0.2, 0.2, 0.2, 2, 2.7, 10.5, 30.3, 146, 1100],
        },
    }

    return rows_to_multipliers[rows][risk]


def plinko_ball_path_to_multiplier_index(path: list[PlinkoBallMove]) -> int:
    return sum(1 for move in path if move == PlinkoBallMove.RIGHT)


def calculate_plinko_multiplier(risk: PlinkoRisk, rows: int, multiplier_index: int) -> float:
    multipliers_table = get_plinko_multipliers_table(risk, rows)
    multiplier = multipliers_table[multiplier_index]

    if multiplier is None:
        raise ValueError(
            f"Could not calculate multiplier for risk({risk}), rows({rows}) & multiplierIndex({multiplier_index})!"
        )

    return multiplier


def to_plinko_risk(input_value: str) -> PlinkoRisk:
    normalized = input_value.lower()
    if normalized == "low":
        return PlinkoRisk.LOW
    if normalized == "medium":
        return PlinkoRisk.MEDIUM
    if normalized == "high":
        return PlinkoRisk.HIGH
    raise ValueError(f"Invalid risk level: {input_value}")

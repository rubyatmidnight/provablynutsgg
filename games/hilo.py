from __future__ import annotations

import math

from .deck import DECK, card_id_to_card
from .provably_fair import RNGOptions, floats_generator

HILO_GAME_MAX_ROUNDS_SOFT_LIMIT = 52


def calculate_hilo_results(options: RNGOptions, limit: int = HILO_GAME_MAX_ROUNDS_SOFT_LIMIT) -> list[str]:
    floats_rng = floats_generator(options)
    results = []
    deck_length = len(DECK)

    for _ in range(limit):
        float_value = next(floats_rng)
        card_id = math.floor(float_value * deck_length)
        results.append(card_id_to_card(card_id))

    return results

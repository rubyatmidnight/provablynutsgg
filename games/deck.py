from __future__ import annotations

from enum import Enum


class CardSuit(str, Enum):
    DIAMONDS = "♦"
    HEART = "♥"
    SPADES = "♠"
    CLUBS = "♣"


CARD_SUITS = (
    CardSuit.DIAMONDS,
    CardSuit.HEART,
    CardSuit.SPADES,
    CardSuit.CLUBS,
)

CARD_RANKS = ("A", 2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K")

DECK = tuple(f"{suit.value}{rank}" for suit in CARD_SUITS for rank in CARD_RANKS)


def get_card_suit(card: str) -> CardSuit:
    for suit in CARD_SUITS:
        if card.startswith(suit.value):
            return suit
    raise ValueError(f"Couldn't get CardSuit of the Card({card})!")


def get_card_rank(card: str):
    for rank in CARD_RANKS:
        if card.endswith(str(rank)):
            return rank
    raise ValueError(f"Couldn't get CardRank of the Card({card})!")


def get_card_rank_value(card: str) -> int:
    rank = get_card_rank(card)
    value = CARD_RANKS.index(rank) + 1
    if value < 1 or value > 13 or value != int(value):
        raise ValueError(f"Couldn't get Card({card}) rank value!")
    return value


def card_to_card_id(card: str) -> int:
    try:
        index = DECK.index(card)
    except ValueError as exc:
        raise ValueError(f"Card({card}) seems to be invalid!") from exc
    return index


def card_id_to_card(card_id: int) -> str:
    if card_id < 0 or card_id >= len(DECK):
        raise ValueError(f"CardId({card_id}) seems to be invalid!")
    return DECK[card_id]


def is_card(card_string: str) -> bool:
    return card_string in DECK

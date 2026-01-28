from __future__ import annotations

from dataclasses import dataclass
import hmac
import hashlib
from typing import Generator


@dataclass(frozen=True)
class RNGOptions:
    server_seed: str
    client_seed: str
    nonce: int


def bytes_generator(options: RNGOptions) -> Generator[int, None, None]:
    current_round = 0
    current_round_cursor = current_round * 32

    while True:
        message = f"{options.client_seed}:{options.nonce}:{current_round}".encode()
        digest = hmac.new(
            options.server_seed.encode(),
            message,
            hashlib.sha256,
        ).digest()

        while current_round_cursor < 32:
            yield int(digest[current_round_cursor])
            current_round_cursor += 1

        current_round_cursor = 0
        current_round += 1


def floats_generator(options: RNGOptions) -> Generator[float, None, None]:
    byte_rng = bytes_generator(options)

    while True:
        bytes_list = [next(byte_rng) for _ in range(4)]
        float_value = sum(value / (256 ** (i + 1)) for i, value in enumerate(bytes_list))
        yield float_value

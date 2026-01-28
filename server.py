from __future__ import annotations

import json
import mimetypes
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from games.chicken import ChickenDifficultySlice, calculate_chicken_death_point
from games.darts import calculate_dart_throw
from games.dice import calculate_dice_roll
from games.hilo import HILO_GAME_MAX_ROUNDS_SOFT_LIMIT, calculate_hilo_results
from games.keno import calculate_keno_hit_positions
from games.mines import calculate_mines_positions
from games.plinko import (
    calculate_plinko_ball_path,
    calculate_plinko_multiplier,
    plinko_ball_path_to_multiplier_index,
    to_plinko_risk,
)
from games.provably_fair import RNGOptions
from games.roulette import calculate_roulette_result, roulette_result_to_color
from games.target import calculate_target_result
from games.tower import TowerDifficulty, calculate_tower_levels

BASE_DIR = Path(__file__).resolve().parent
WEB_DIR = BASE_DIR


def _read_json(handler: BaseHTTPRequestHandler) -> dict:
    length = int(handler.headers.get("Content-Length", "0"))
    payload = handler.rfile.read(length) if length else b"{}"
    if not payload:
        return {}
    return json.loads(payload.decode("utf-8"))


def _send_json(handler: BaseHTTPRequestHandler, payload: dict, status: int = 200) -> None:
    response = json.dumps(payload).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Access-Control-Allow-Origin", "*")
    handler.send_header("Access-Control-Allow-Headers", "Content-Type")
    handler.send_header("Content-Length", str(len(response)))
    handler.end_headers()
    handler.wfile.write(response)


def _parse_rng_options(payload: dict) -> RNGOptions:
    return RNGOptions(
        server_seed=str(payload["serverSeed"]),
        client_seed=str(payload["clientSeed"]),
        nonce=int(payload["nonce"]),
    )


class Handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()

    def do_POST(self) -> None:
        try:
            payload = _read_json(self)
            options = _parse_rng_options(payload)
            parsed = urlparse(self.path)
            if parsed.path == "/api/dice":
                roll = calculate_dice_roll(options)
                return _send_json(self, {"roll": roll})
            if parsed.path == "/api/keno":
                hits = calculate_keno_hit_positions(options)
                return _send_json(self, {"hits": hits})
            if parsed.path == "/api/mines":
                mines = int(payload["mines"])
                positions = calculate_mines_positions(options, mines)
                return _send_json(self, {"positions": positions})
            if parsed.path == "/api/roulette":
                result = calculate_roulette_result(options)
                color = roulette_result_to_color(result).value
                return _send_json(self, {"result": result, "color": color})
            if parsed.path == "/api/target":
                house_edge = float(payload.get("houseEdge", 0.02))
                crash_point = calculate_target_result(options, house_edge=house_edge)
                return _send_json(self, {"crashPoint": crash_point})
            if parsed.path == "/api/plinko":
                rows = int(payload["rows"])
                risk = to_plinko_risk(str(payload["risk"]))
                path = calculate_plinko_ball_path(options, rows)
                multiplier_index = plinko_ball_path_to_multiplier_index(path)
                multiplier = calculate_plinko_multiplier(risk, rows, multiplier_index)
                return _send_json(
                    self,
                    {
                        "path": [move.value for move in path],
                        "multiplierIndex": multiplier_index,
                        "multiplier": multiplier,
                    },
                )
            if parsed.path == "/api/tower":
                levels = int(payload["levels"])
                difficulty = TowerDifficulty(str(payload["difficulty"]))
                tower_levels = calculate_tower_levels(options, difficulty, levels)
                return _send_json(
                    self,
                    {
                        "levels": [[tile.value for tile in level] for level in tower_levels],
                    },
                )
            if parsed.path == "/api/chicken":
                difficulty_input = payload.get("difficultySlice", payload.get("difficulty", "EASY"))
                difficulty = ChickenDifficultySlice[str(difficulty_input).upper()]
                death_point = calculate_chicken_death_point(options, difficulty)
                return _send_json(self, {"deathPoint": death_point})
            if parsed.path == "/api/darts":
                dart = calculate_dart_throw(options)
                return _send_json(self, dart)
            if parsed.path == "/api/hilo":
                limit = int(payload.get("limit", HILO_GAME_MAX_ROUNDS_SOFT_LIMIT))
                cards = calculate_hilo_results(options, limit=limit)
                return _send_json(self, {"cards": cards})
            return _send_json(self, {"error": "Not found"}, status=404)
        except Exception as exc:
            return _send_json(self, {"error": str(exc)}, status=400)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path.startswith("/api/"):
            return _send_json(self, {"error": "Not found"}, status=404)

        relative_path = parsed.path.lstrip("/") or "index.html"
        file_path = (WEB_DIR / relative_path).resolve()
        if WEB_DIR not in file_path.parents and file_path != WEB_DIR:
            return _send_json(self, {"error": "Not found"}, status=404)
        if not file_path.exists() or not file_path.is_file():
            return _send_json(self, {"error": "Not found"}, status=404)

        content_type, _ = mimetypes.guess_type(file_path.as_posix())
        content_type = content_type or "application/octet-stream"
        data = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def run(host: str = "127.0.0.1", port: int = 8000) -> None:
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"Serving on http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    host = "127.0.0.1"
    port = 8902
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    if len(sys.argv) > 2:
        host = sys.argv[2]
    run(host=host, port=port)

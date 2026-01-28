# Nuts.gg local verifiers

This is a collection of local verifiers with the games from [nuts.gg](https://nuts.gg) written in Python instead of the native TypeScript.

Most of the games are code-standard, and most online verifiers can be used. 

# Why do I re-write them in Python?

This lets me make sure the implementation is durable to languages and strengthens my confidence in their method (and i like python).

Run the local verifier server and open the UI.

The default port is `8902`. To run on a different port, use `python server.py <port>`.

## Quick start

- Clone the repo in cli `git clone https://github.com/nutsgg/local-verifiers.git`
- No dependencies needed, just Python 3.10+, all used are core libraries
- `python server.py` (or `python server.py <port>` for a custom port)
- Open `http://127.0.0.1:8902`
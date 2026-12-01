# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in at most 4,096 bytes of Python,
written from scratch for the make.fun bounty
[Tiny Checkers](https://make.fun/c/tiny-checkers-01-run-20261201)
(the strongest checkers engine in 4 KB of Python).

## How it plays

`main.py` is the whole engine. It talks to the make.fun env over HTTP
(`MAKEFUN_ENV_URL`): `POST /game` serves the game in play, `POST /move`
sends a move as the squares its piece stands on in turn (`c3d4`, `a3c5e7`).

## Inside

- **64-bit bitboards** — one bit per square, pieces as black/white/king
  bitboards; moves by shifts with file-edge masks.
- **Move generator** — compulsory captures with full multi-jump sequences
  (recursive), crowning ends the move, kings move all four diagonals.
  Verified against a brute-force 8x8 reference on 4,274 random positions
  with zero mismatches.
- **Search** — negamax alpha-beta with a transposition table, move ordering
  (captures first, then piece-square gain), and quiescence that extends
  through forced captures. Iterative deepening to a **fixed node budget**
  (20,000 nodes a move), never a clock, so replays play the same moves.
- **Evaluation** — material (man 100, king 300) plus piece-square tables
  (advancement, centre, back-rank) for men and kings.
- Deterministic, standard library only, no model calls.

## Files

- `main.py` — the engine (<= 4,096 bytes)
- `LICENSE` — MIT

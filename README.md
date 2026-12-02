# Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wfs676830522-cloud/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wfs676830522-cloud/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny English draughts (8x8 checkers) engine in 4,096 bytes of Python,
built for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)
`tiny-checkers-01` bounty.

## How it plays

- **Bitboards.** The board is four 64-bit integers (black men/kings, white
  men/kings). Move generation is vectorised bit operations: captures are
  detected for all pieces at once, then multi-jump sequences are enumerated
  per jumping piece. Compulsory capture, crowning ends the move, 40 plies
  without a capture is a draw — all per the bounty rules.
- **Search.** Alpha-beta with iterative deepening under a fixed node budget
  (12,000 nodes a move, so play is fully deterministic — no clock, no
  randomness), a transposition table holding the best move, and a
  capture-only quiescence search past the horizon.
- **Evaluation.** Material (man 100, king 260) plus positional terms:
  a bonus for men close to promotion, and a centralisation bonus for kings.

## Files

- `main.py` — the whole engine (4,070 bytes). Standard library only.
  It speaks the bounty environment protocol (`MAKEFUN_ENV_URL`).
- `LICENSE` — MIT.

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

It plays a full trial (up to 24 games) against the house ladder and exits.

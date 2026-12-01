# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ww0917/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ww0917/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine (alpha-beta, fixed node budget) for make.fun's tiny checkers bounty, $250 in USDC. `main.py` is the whole engine: alpha-beta with iterative deepening to a fixed 10,000-node budget per move (depth 14), capture quiescence, a Zobrist transposition table, history move ordering, an incremental evaluation (material: man 100, king 175; advancement, centre and back-rank terms, tempo) with endgame scaling, and a 40-ply no-capture draw. No clock, no randomness: the same position always gets the same move, so a trial replays move for move. Python 3.13, standard library only.

It plays through the env at `MAKEFUN_ENV_URL`: `POST /game {}` serves the game in play, `POST /move {"game": n, "move": "c3d4"}` plays a move, and it exits when `/game` answers `{"status": "done"}`.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18084 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mehrshad22020/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mehrshad22020/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in a single 4,071-byte Python file: negamax alpha-beta search with PVS, a transposition table and capture extensions (a leaf is never a capture position), a calibrated evaluation (man 100, king 150, piece-square terms, and a trade term that grows a material lead as pieces come off), and a deterministic whole-trial node governor instead of a clock, so a replayed trial repeats every move.

## Run it

```sh
MAKEFUN_ENV_URL=<game environment url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=t58rzhc9&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

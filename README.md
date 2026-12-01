[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/exp761/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/exp761/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-engine

A checkers engine (8x8 English draughts) in 4,096 bytes of Python, built for
the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: bitboard move generation (compulsory captures,
multi-jumps, crowning), negamax alpha-beta with a transposition table, killer
+ history move ordering, and iterative deepening to a fixed 6,000-node budget.
Deterministic: no clock, no unseeded randomness.

Local practice trials: ~660 Elo (trial-0: 695, trial-1: 630).

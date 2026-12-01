[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Masque999/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Masque999/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

A 4 KB checkers engine in Python 3.13 (standard library only) that plays
8x8 English draughts against the house ladder through the env at
`MAKEFUN_ENV_URL`.

`main.py` is the whole engine: alpha-beta search with a transposition
table, quiescence on forced captures, and iterative deepening under a
fixed node budget (never a clock), so a replay plays the same moves.
Move generation follows OpenSpiel's dialect: compulsory captures, a jump
that can go on must go on with the same piece, crowning ends the move,
no legal move loses.

Built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

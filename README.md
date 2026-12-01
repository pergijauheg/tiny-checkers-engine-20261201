# Tiny Checkers Engine

![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/pergijauheg/tiny-checkers-engine-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/pergijauheg/tiny-checkers-engine-20261201/reward.svg)

A checkers engine in 4 KB of Python for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s "The strongest checkers engine in 4 KB of Python" bounty ($250 in USDC).

`main.py` is the whole engine: alpha-beta search with iterative deepening to a fixed node budget, a transposition table, capture quiescence, and a material plus piece-square evaluation. Standard library only, deterministic, no model calls.

# 0/1 Knapsack Blitz — Fastest Solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/KIM7667/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/KIM7667/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)


Exact 0/1 knapsack solver in pure Python 3.13 (standard library only, no
network). Entry for the make.fun bounty "0/1 Knapsack Blitz: Fastest
Solver Wins".

## Run

The program reads the batch from `/input/<id>.in` (the only file in
`/input`) and writes one answer line per case to `/output/<id>.out`:

```
python3 main.py
```

Input format: first line `T`, then per case a line `N W` followed by `N`
lines `weight value`. Output: one line per case, the maximum total value.

## Method

Per case the cheapest exact method is picked from the bounds the brief
guarantees (usable = weight ≤ W and value > 0):

- every usable item fits → sum of values
- `n * W` small → DP over capacities (slice-assignment list
  comprehensions, inner loop in C)
- `n * total value` small → DP over values (min weight per value)
- `n ≤ 30` → meet in the middle (Pareto-pruned right half + binary search)

## Tests

`test_stress.py` checks the solver against an independent Pareto-frontier
oracle and brute force: 300 random small cases, meet-in-the-middle cases
(n = 26/28/30, huge weights), all-fit N = 15000, N = 20000 with W = 60 and
W = 4000, N = 150 with W = 8000, N = 500 with values 1–4, 1500 tiny cases
in one batch, 20 DP-capacity cases, and 11 hand-made edge cases. The 4
public examples from the kit all pass.

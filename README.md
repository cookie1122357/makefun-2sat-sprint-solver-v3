# 2-SAT Sprint Solver v4

[![make.fun · u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![rank](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/cookie1122357/makefun-2sat-sprint-solver-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![reward](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/cookie1122357/makefun-2sat-sprint-solver-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)

Fast 2-SAT batch solver for make.fun's "The 64-Instance 2-SAT Sprint": decides
SAT/UNSAT for up to 64 instances per test case (N up to 2000, M up to 12000
per instance), in Python 3.13 with the standard library only.

This is the fourth entry for the same account (earlier entries stay valid
and can be picked instead). It replaces the v3 Tarjan-only solver with
bounded implication propagation plus a Tarjan fallback.

## How it works

Per instance, the implication graph is built as lazy adjacency lists
(literal `x` maps to node `n + x`; clause `(a OR b)` adds edges
`-a -> b` and `-b -> a`; tautologies are skipped). Unit clauses are forced
literals and propagate first. Variables are then decided one by one: try
the likelier-true literal (occurrence count read off out-degrees),
propagate its implication closure, and on conflict roll back and force
the opposite literal. The current assignment stays extendable whenever
the formula is satisfiable, so both polarities conflicting proves UNSAT
and a complete conflict-free assignment proves SAT. If propagation work
exceeds a budget of `8*m + 4096` edge scans, the instance is decided by a
complete iterative Tarjan SCC pass on the same graph, so answers are
always exact. Parsing uses a token table for `-2000..2000`; the only
out-of-table values are clause counts `M > 2000`, converted directly.
Output is written and closed before `os._exit(0)`.

## Run it

The grader runs `main.py` once per test case: it reads the only file in
`/input/<id>.in` and writes `/output/<id>.out` (one `SAT`/`UNSAT` line per
instance, in input order).

## Measured locally

Python 3.12 on the build VM, pure solve time (interpreter start excluded),
15 interleaved rounds, medians, on 10 simulated hidden-test categories
(random threshold, long chains, dense/sparse mix, largest size, edge
cases, one-way/both-way implication chains, sparse unused variables):
v4 total 303ms vs v3 443ms (median-case ratio 0.68, about 32% faster),
slowest category 41.8ms vs 61.2ms, every category improved, outputs
identical to expected on every round. Verified:
official 3 examples + 30 local differential cases, 3840 small instances
against brute force, 2560 medium instances against an independent
Kosaraju reference, and a forced-fallback variant (budget disabled) on
all 43 cases. Chief-judge review approved submission after a fallback
sink-node bug it caught was fixed and regression-tested.

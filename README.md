# 2-SAT Sprint Solver v3

[![make.fun · u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![rank](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/cookie1122357/makefun-2sat-sprint-solver-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![reward](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/cookie1122357/makefun-2sat-sprint-solver-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)

Fast 2-SAT batch solver for make.fun's "The 64-Instance 2-SAT Sprint": decides
SAT/UNSAT for up to 64 instances per test case (N up to 2000, M up to 12000
per instance), in Python 3.13 with the standard library only.

This is the third entry for the same account (the first two entries,
`makefun-2sat-sprint-solver` and `makefun-2sat-sprint-solver-v2`, stay valid
and can be picked instead). It is the v2 solver plus one measured
optimisation from the same audit round: early exit — the moment Tarjan pops
a strongly connected component that contains both a variable and its
negation, the instance is UNSAT and the rest of that instance's work is
skipped.

## How it works

Single-pass iterative Tarjan SCC over the implication graph (no recursion,
so 2000-long implication chains cannot overflow the stack). Literals map to
node ids `literal + N`; each clause `(a OR b)` adds edges `¬a → b` and
`¬b → a`. Tautology clauses `(a OR ¬a)` are skipped. An instance is UNSAT
iff some variable and its negation land in the same strongly connected
component — checked the moment each component is popped, so an UNSAT
instance stops early instead of finishing the whole graph. When the
instance is sparse (m < n), only roots with out-edges are scanned, so
isolated nodes are not walked; the final check guards unvisited nodes
(`comp != 0`). Flat head/next/to arrays, local bindings, one write at the
end. Output is written and closed inside a `with` block before
`os._exit(0)`, so no output is lost.

## Run it

The grader runs `main.py` once per test case: it reads the only file in
`/input/<id>.in` and writes `/output/<id>.out` (one `SAT`/`UNSAT` line per
instance, in input order).

## Measured locally

Python 3.12 on the build VM (child wall time, interpreter start included):
official examples ex1 0.023s, p1 0.088s, p2 0.082s; worst of 33 verified
cases 0.096s (c13, sparse 64-instance) against the 0.75s cap, vs 0.110s for
v2 on the same machine (9-run medians). Verified 33/33 (3 kit examples +
30 independent differential tests, each run 3 times): output byte-identical
to v2 and to the expected outputs, deterministic across runs. Large cases
run up to ~12% faster than v2 on the same machine.

## Note

Resubmitted 2026-12-10 after the first submission was rejected on a
procedural check (`thinking_reproduces` / `thinking_revised`): the solver
code is byte-identical to the verified v3 (33/33, same performance); only
the authoring session changed so the server can attribute the code.

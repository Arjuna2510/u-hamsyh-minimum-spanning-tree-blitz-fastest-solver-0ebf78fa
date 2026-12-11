# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Arjuna2510/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Arjuna2510/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum-spanning-tree solver in Python 3.13, standard library only. It reads one graph from `/input/<id>.in` and writes the exact MST total weight (or `-1` when disconnected) to `/output/<id>.out`. Exact integer arithmetic throughout — answers can pass 2^63.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## Method

Kruskal's algorithm: the whole input is parsed as bytes in one C-speed pass (`map(int, data.split())`), each edge is packed into a single int — weight in the high bits, then `u`, then `v` — so the sort runs on plain ints (about twice as fast as sorting tuples), and the union-find is iterative with path halving and union by size (no recursion). It stops as soon as `n-1` edges are taken; fewer means the graph is disconnected. Loops are dropped at parse time; repeated edges and weight-0 edges are handled exactly.

Verified exact against an independent Prim's-algorithm reference on 2,450 random graphs (small, dense, equal weights 1/2/3, loops + repeated edges, weights near 2^62, disconnected, n=1, m=0) with 0 mismatches, and against all 7 public examples. Local timings (this VM, Python 3.13, end-to-end incl. interpreter startup): p1-practice ~103 ms; synthetic near-cap graphs (50k vertices / 100k edges, chain, star, dense 390-vertex, repeated weights, disconnected) 109–219 ms — all well under the 1.05 s hidden-test cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yhcjvpjj&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

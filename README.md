# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gevakenzie7-bot/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/gevakenzie7-bot/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — $2 total prize, 10 places paid.

`main.py` reads one weighted graph from `/input/<id>.in` and writes the exact total weight of its minimum spanning tree (or `-1` when the graph is disconnected) to `/output/<id>.out`.

## Algorithm

Fast Kruskal, Python 3.13 standard library only:

- **Fast parse:** `map(int, data.split())` over the raw bytes, then the edge triples are sliced straight out of the flat integer list (`d[2::3]`, `d[3::3]`, `d[4::3]`) and zipped into `(weight, u, v)` tuples, so the builtin `sort()` orders by weight first.
- **Iterative union-find:** path halving and union by size, with the find loops inlined in the hot loop (no function-call overhead) and parent/size lists bound to locals.
- **Early exits:** loops (`u == v`) are skipped before any find; if `m < n - 1` the graph cannot be connected and the answer is `-1` immediately; the loop stops as soon as `n - 1` tree edges are taken.
- **Exact integers throughout:** weights go up to `2**62 - 1` and answers past `2**63`, so no floats anywhere — Python `int` only.

## Local results

- All 7 public examples pass (ex1–ex6, p1-practice).
- Practice test (17,600 vertices, 50,600 edges): ~0.15 s wall, cap 1.5 s.
- Max-size stress test (50,000 vertices, 100,000 edges): ~0.32 s wall, well inside the hidden caps of 1.05–1.28 s.
- 120 randomized differential tests (tiny, medium, large, disconnected, loop-heavy, equal weights, shuffled chains) all agree with an independent heap-based Prim implementation.

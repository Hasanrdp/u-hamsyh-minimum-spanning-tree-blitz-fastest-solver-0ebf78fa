# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Hasanrdp/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Hasanrdp/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3.13
(standard library only). It reads one weighted undirected graph and
writes the total weight of its minimum spanning tree, or `-1` when the
graph is not connected.

## How it runs

```sh
python3 main.py
```

For each test the program reads the graph from `/input/<id>.in`
(the only file in `/input`) and writes its answer to
`/output/<id>.out`. Standard input and standard output are not used.
The first line holds `n` (vertices) and `m` (edges); each of the next
`m` lines holds `u v w`, an undirected edge between vertices `u` and
`v` (0-based) of weight `w`, where `0 <= w < 2**62`. The answer is
one line: the exact MST total weight, or `-1`. A graph of one vertex
is connected and its answer is `0`. The answer can pass `2**63` and
is written in full.

## Method

Kruskal's algorithm, tuned for constant factors:

- The input bytes are split and converted with one lazy
  `map(int, ...)` stream, so no intermediate list of all numbers is
  ever built. Edges come off the stream as `(u, v, w)` triples.
- Edges are sorted once by weight with a C-level key
  (`itemgetter(2)`), so equal weights cost plain integer compares.
- Union-find with union by size and path halving, inlined in the
  scan loop, stopping as soon as `n - 1` tree edges are taken.
  Loops and repeated edges need no special case: a loop's ends are
  already in the same set, and a repeated edge is skipped once its
  ends are joined.

## Local trials

All 7 public examples pass, including the practice test
(17,600 vertices, 50,600 edges, answer
`16852277187083699135348`). On this machine the practice test takes
about 0.13 s wall per run including Python start-up, and the
hidden-shaped trials (dense, repeated weights, long chain, star,
disconnected, loops and repeated edges, zeros and giants) each take
about 0.12–0.18 s. Two runs of the same case write identical bytes.

Correctness was also checked against an independent heap-based Prim
implementation on 224 generated cases: targeted edge cases (one
vertex, no edges, loops only, repeated edges, weights at `2**62 - 1`
with totals past `2**63`) plus random small and medium graphs with
loops, multi-edges, disconnections and giant weights. All agree.

## License

MIT — see `LICENSE`.

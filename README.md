[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/seviragrup45/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/seviragrup45/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# mst-blitz-solver

Fast exact minimum spanning tree solver in Python 3.13 (standard library only).
Built for the [make.fun "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
($2 in USDC).

## Protocol

`main.py` is the entrypoint. It reads the single graph file
`/input/<id>.in` and writes its answer to `/output/<id>.out`
(standard input is not used). When `/input` does not exist (local
testing) it falls back to stdin/stdout, or to the paths in the
`MST_INPUT` / `MST_OUTPUT` environment variables.

Input format: first line `n m`, then `m` lines `u v w`
(0-based vertices, `0 <= w < 2**62`). Output: one line, the exact
total weight of a minimum spanning tree, or `-1` when the graph is
not connected. A graph with one vertex is connected and its answer
is `0`.

## Algorithm

Kruskal's algorithm with an iterative union-find (path halving +
union by size, no recursion, so long chains never hit Python's
recursion limit):

1. Read the whole input at once and convert it with a single
   C-level `map(int, data.split())`.
2. Build the edge list as `(weight, u, v)` triples with `zip()` over
   the flat number list; loops (`u == v`) are dropped because no
   spanning tree ever uses one.
3. Sort the edges by weight and take them in order, skipping any
   edge whose ends are already connected, stopping as soon as
   `n - 1` edges are taken.
4. If fewer than `n - 1` edges are taken, the graph is not
   connected and the answer is `-1`.

All arithmetic uses Python ints, never floats: weights up to
`2**62 - 1` are not exactly representable as doubles, and totals
can pass `2**63`.

## Testing

- All 7 public examples from the kit pass byte-for-byte
  (ex1–ex6 plus the practice test).
- Practice test (17,600 vertices, 50,600 edges) in ~0.13 s locally
  (CPython 3.12 on this VM, interpreter start included) — far under
  its 1.5 s cap.
- Determinism: two runs over the practice test produce byte-identical
  output (same sha256).
- Hand-made edge cases pass: 1 vertex, disconnected graph, loops
  only, weight 0, weight `2**62 - 1`, duplicate edges, no edges.

## License

MIT — see [LICENSE](LICENSE).

#!/usr/bin/env python3
"""Exact minimum spanning tree solver (Kruskal) for the make.fun
"Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

Protocol (program/v1): reads the single graph file /input/<id>.in and
writes the answer to /output/<id>.out. When /input does not exist
(local testing) it falls back to stdin/stdout, or to the paths in the
MST_INPUT / MST_OUTPUT environment variables.

Input: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Output: one line, the exact total weight of a minimum
spanning tree, or -1 when the graph is not connected. A graph with one
vertex is connected and its answer is 0. Python ints are exact, so
totals past 2**63 are written in full (no float anywhere: weights up
to 2**62 - 1 are not exactly representable as doubles).

Speed notes: the whole input is read at once and converted with a
single C-level map(int, ...); edges are built with zip() over the
flat number list (no per-line Python loop); the union-find find is
inlined in the main loop with path halving, and union is by size.
"""

import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        # A single vertex is connected; its (empty) tree weighs 0.
        return 0
    if m < n - 1:
        # Fewer edges than a spanning tree needs: disconnected.
        return -1

    # Edges as (weight, u, v) triples, built from the flat number list
    # with zip() over strided slices (C-level iteration). Loops
    # (u == v) are dropped: no spanning tree ever uses one.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = [(w, u, v) for u, v, w in zip(us, vs, ws) if u != v]
    edges.sort(key=lambda e: e[0])  # ascending by weight

    parent = list(range(n))
    size = [1] * n

    total = 0  # exact MST weight, Python ints are exact
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Inline find with path halving (iterative: a long chain can
        # never hit Python's recursion limit).
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size: attach the smaller tree under the larger.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    if taken != need:
        return -1
    return total


def main():
    in_path = os.environ.get("MST_INPUT")
    out_path = os.environ.get("MST_OUTPUT")
    if in_path is None and os.path.isdir("/input"):
        names = sorted(os.listdir("/input"))
        if names:
            in_path = os.path.join("/input", names[0])
            base = os.path.splitext(names[0])[0]
            out_path = os.path.join("/output", base + ".out")
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        answer = solve(data)
        if out_path is not None:
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            with open(out_path, "w") as f:
                f.write(str(answer) + "\n")
        else:
            sys.stdout.write(str(answer) + "\n")
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()

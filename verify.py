#!/usr/bin/env python3
"""Independent verifier for the Erdos #581 witnesses (stdlib only).

Builds the circulant graph on Z/13 with differences {1,5} (26 edges)
and its subgraphs obtained by deleting (0,1) [25 edges],
(0,1),(0,12) [24 edges] and additionally (4,9) [23 edges].  Checks
each is triangle-free and computes its maxcut by enumerating all
2^12 partitions.  Also verifies the disconnected-split lower bounds
from the OEIS A401972 values f(0..23) quoted in the README, and runs
negative controls (a graph with a triangle, and a wrong maxcut
claim, must be rejected).
"""
import itertools
import sys

OEIS_F = [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 8, 9,
          10, 11, 12, 12, 13, 14, 14, 15, 16, 16, 17, 18]


def circulant(n, diffs):
    return sorted({tuple(sorted((i, (i + d) % n)))
                   for i in range(n) for d in diffs})


def triangle_free(n, edges):
    es = set(edges)
    return all(not ((a, b) in es and (a, c) in es and (b, c) in es)
               for a, b, c in itertools.combinations(range(n), 3))


def maxcut(n, edges):
    return max(sum(1 for u, v in edges if ((mask >> u) & 1) != ((mask >> v) & 1))
               for mask in range(1 << (n - 1)))


def check(n, edges, m, mc):
    return (len(edges) == m and triangle_free(n, edges)
            and maxcut(n, edges) == mc)


def main():
    base = circulant(13, (1, 5))
    cases = [
        (base, 26, 20),
        ([e for e in base if e != (0, 1)], 25, 20),
        ([e for e in base if e not in ((0, 1), (0, 12))], 24, 19),
        ([e for e in base if e not in ((0, 1), (0, 12), (4, 9))], 23, 18),
    ]
    for edges, m, mc in cases:
        assert check(13, edges, m, mc), (m, mc)
        print(f"m={m}: triangle-free, maxcut={mc}: OK")
    # disconnected splits for m=24 from OEIS values f(0..23):
    # min over a=1..23 of f(a)+f(24-a) must be >= 19
    splits = [(OEIS_F[a] + OEIS_F[24 - a], a) for a in range(1, 24)]
    assert min(splits)[0] >= 19, min(splits)
    print("disconnected m=24 splits >= 19 (OEIS f<=23): OK", min(splits))
    # monotonicity inputs quoted: f(23)=18 gives f(24)>=18
    assert OEIS_F[23] == 18
    # negative controls
    tri = cases[2][0] + [(0, 5)]  # re-adding creates? use explicit triangle
    tri = [(0, 1), (1, 2), (0, 2)] + cases[2][0][:21]
    assert not check(13, tri, 24, 19)
    assert not check(13, cases[2][0], 24, 18)
    assert not check(13, cases[2][0], 23, 19)
    print("negative controls (triangle / wrong maxcut / wrong m rejected): OK")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    sys.exit(main())

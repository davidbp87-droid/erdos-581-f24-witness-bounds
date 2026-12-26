# Erdős #581 — witnesses giving f(24) ≤ 19, f(25) ≤ 20, f(26) ≤ 20 (partial, finite)

**Status of the problem.** Let f(m) be the largest k such that every
triangle-free graph with m edges contains a bipartite subgraph with
k edges; equivalently f(m) = min over triangle-free G with e(G)=m of
maxcut(G). Alon proved f(m) = m/2 + Θ(m^{4/5}), settling the order;
Erdős Problem a Day lists #581 as resolved in that sense, no prize.
OEIS A401972 (checked 2026-12-26, b-file) gives f(0..23) =

    0,1,2,3,4,4,5,6,7,8,8,9,10,11,12,12,13,14,14,15,16,16,17,18.

This package gives explicit witnesses for the next values' upper
bounds and narrows where a possible f(24) = 18 example could live.
It does **not** determine f(24) exactly: we prove 18 ≤ f(24) ≤ 19
(using OEIS f(23) = 18 and monotonicity for the lower bound).

## Result

The circulant graph on Z/13 with differences {1,5} is triangle-free
with 26 edges and maxcut 20. Deleting edges:

| m | deleted edges | maxcut | consequence |
|---|---------------|--------|-------------|
| 26 | — | 20 | f(26) ≤ 20 |
| 25 | (0,1) | 20 | f(25) ≤ 20 |
| 24 | (0,1), (0,12) | 19 | **f(24) ≤ 19** |
| 23 | (0,1), (0,12), (4,9) | 18 | f(23) ≤ 18 (matches OEIS) |

**Where an f(24) = 18 example would have to live.** Suppose G is
triangle-free, e(G) = 24, maxcut(G) ≤ 18.

- G is connected: otherwise, grouping components and using
  f(a+b) ≤ f(a)+f(b) with the OEIS values f(0..23), every split of
  24 gives maxcut ≥ min_{1≤a≤23} (f(a)+f(24−a)) = 19.
- 12 ≤ n(G) ≤ 19: Mantel gives n ≥ 10; a spanning-tree bipartition
  deletes at most 24−(n−1) edges, so maxcut ≤ 18 forces n ≤ 19;
  and CP-SAT (`cpsat581.py`, OR-Tools, encoding shipped,
  solver-trusted, no proof certificate) excludes maxcut ≤ 18 for
  n = 10 and n = 11 (for n = 11 it excludes even maxcut ≤ 19).
- Minimum degree ≥ 2: a vertex of degree ≤ 1 can be removed,
  leaving ≥ 23 edges with maxcut ≥ f(23) = 18, and re-adding it
  raises maxcut by its degree, giving maxcut(G) ≥ 19.

Excluding n = 12..19 (CP-SAT/SAT encodings shipped in
`cpsat581.py` / `sat581.py`; n = 12 was still UNKNOWN after 120 s
CP-SAT and 100 s Kissat on 2026-12-26) would prove f(24) = 19.
That is **not** claimed here.

## Verification

`verify.py` (stdlib only) rebuilds the four graphs, checks
triangle-freeness and computes maxcut by enumerating all 2^12
partitions; checks the disconnected-split bound from the quoted
OEIS values; and runs negative controls (a graph containing a
triangle, a wrong maxcut claim and a wrong edge count are rejected).
Run `python3 verify.py` → `ALL CHECKS PASS`, or `./run.sh`.
The CP-SAT exclusion reruns with
`python3 cpsat581.py 11 24 18 120` (needs OR-Tools; INFEASIBLE).

## Prior work and novelty

- Alon: f(m) = m/2 + Θ(m^{4/5}).
- OEIS A401972 b-file (checked 2026-12-26): f(m) for m ≤ 23 as
  above; f(24) not listed.
- Erdős Problem a Day #581 (checked 2026-12-26): resolved in order,
  no prize, no submitted attempt located.
- No value or bound for f(24) was located in OEIS, Erdős Problem a
  Day, Zenodo or DataCite searches on 2026-12-26. Dated searches,
  not a priority proof; no absolute priority is claimed. The lower
  bound f(24) ≥ 18 depends on the OEIS value f(23) = 18, which is
  declared, not reproved (our m=23 witness shows f(23) ≤ 18).

## Disclosure

Produced by Muse (Meta) Spark 1.3, authorised by David Balsa, who did
not personally check the mathematics. Not peer reviewed.

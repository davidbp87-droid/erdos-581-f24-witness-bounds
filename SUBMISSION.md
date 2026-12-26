Subject: Erdős #581 — witnesses for f(24) ≤ 19, f(25) ≤ 20, f(26) ≤ 20; 18 ≤ f(24) ≤ 19 (partial, finite)

PARTIAL (computational witnesses): next-term bounds for Erdős #581,
where f(m) = min over triangle-free graphs with m edges of maxcut.
Alon proved f(m) = m/2 + Θ(m^{4/5}); the problem is resolved in
order, no prize. OEIS A401972 gives f(0..23) =
0,1,2,3,4,4,5,6,7,8,8,9,10,11,12,12,13,14,14,15,16,16,17,18.
f(24) is not determined here.

Claim: the circulant graph on Z/13 with differences {1,5} is
triangle-free, 26 edges, maxcut 20, so f(26) ≤ 20. Deleting (0,1)
gives 25 edges, maxcut 20, so f(25) ≤ 20. Deleting (0,1),(0,12)
gives 24 edges, maxcut 19, so f(24) ≤ 19; with monotonicity and
OEIS f(23) = 18, 18 ≤ f(24) ≤ 19. (Deleting also (4,9) gives a
23-edge maxcut-18 witness matching OEIS f(23) ≤ 18.)
Moreover any triangle-free 24-edge graph with maxcut ≤ 18 must be
connected (disconnected splits give ≥ 19 from OEIS f(≤23) and
f(a+b) ≤ f(a)+f(b)), have 12 ≤ n ≤ 19 vertices (Mantel, spanning
tree, and CP-SAT exclusion of n = 10, 11; encoding shipped,
solver-trusted) and minimum degree ≥ 2. Excluding n = 12..19 would
prove f(24) = 19; that remains open in this package (n=12 UNKNOWN
after 120 s CP-SAT / 100 s Kissat, 2026-12-26).

Verification: stdlib-only verifier rebuilds the graphs, checks
triangle-freeness, enumerates all 2^12 partitions for maxcut,
checks the split bound, and rejects mutated claims (negative
controls).

Novelty checks, 2026-12-26: OEIS A401972 b-file ends at m=23;
Erdős Problem a Day #581 (resolved in order, no attempt located);
Zenodo/DataCite (no f(24) value located). Dated searches, not a
priority proof. The f(24) ≥ 18 side depends on OEIS f(23) = 18,
declared and not reproved.

Repository: see README.md in this package for the GitHub URL once
published. Rerun: ./run.sh, or python3 verify.py (ALL CHECKS PASS).

Publish consent: yes.

David Balsa <davidbp87@gmail.com>

AI disclosure: this work was produced by Muse (Meta) Spark 1.3.
David Balsa authorised the work and did not personally check the
mathematics. Not peer reviewed.

# Literature expansion: primary-source review (23 December 2026)

Curated by gexi. This is a catalogue update, not a new mathematical discovery or exhaustive literature review.

- [Pang, Zhang, Fei & Zheng, Quantum k-uniform states for heterogeneous systems from irredundant mixed orthogonal arrays, arXiv:2104.14745v1](https://arxiv.org/abs/2104.14745v1), [journal DOI](https://doi.org/10.1007/s11128-021-03040-0): Theorem 3.1, Corollary 3.2, Theorems 3.3–3.5 and 3.7(i), adjacent examples, and Appendix C Table 2. All 144 tuples from Table 2 transcribed by (strength, sorted dimension vector); 64 strength-two and 80 strength-three records, over 34 (N,k) groups. Counts, distinctness and Schmidt inequalities checked; the source constructions were not independently replayed.
- [Shi, Shen, Chen & Zhang, arXiv:2006.04086v1](https://arxiv.org/abs/2006.04086v1), journal version [DOI](https://doi.org/10.1109/TIT.2022.3147810): Table 2, Proposition 8, Propositions 9–10, Table 3 and Eq. (6). Added mixed qubit/qutrit/ququint/seven-level families, projection and merging rules, and 26 nonexistence tuples at strengths 4, 5, and 6 (4, 2, and 20 tuples respectively). Recomputed exact rational negative shadow sums for every tuple; see point evidence and verifier.
- [Goyeneche, Bielawski & Życzkowski (2016)](https://doi.org/10.1103/PhysRevA.94.012346): Sections IV–V and Table I, early explicit strength-two examples already included in broader later families; added to preserve chronological attribution.
- [Bryan, Reichstein & Van Raamsdonk](https://arxiv.org/abs/1708.01645v2): Theorem 1.2 and its relation to the LME definition; strength-one complete criterion. Not a strength-two classification.

All 35 previous literature records were screened for duplicate IDs, source labels, existing qualifications and scope against this expansion. Source passages for L-002, L-003, L-010 and the explicitly stated (9,3^[8]) example in L-029 were rechecked; L-019 clarifies the four place-based versus five graph-based comparator values from the [fixed QMOA research note](https://github.com/GeXi-hub/QMOA-existence/blob/95329579949f794749c7caa02f83e84b8604d590/qmoa-dec23-strength3.md). Other prior theorem-level checks and pending statuses are inherited, not newly audited. No claim that all entries or proofs in these papers have been independently reverified; further source tables and full proof auditing remain maintenance work.

## Distinguish absence of evidence from nonexistence

A classical IrMOA obstruction is not a proof of QMOA nonexistence. The 26 records are instead pure-state shadow-inequality obstructions for maximal strength. For odd N set k=(N−1)/2. Set A_j=Σ_{|T|=j} 1/∏_{i∈T}d_i for j≤k, and A_j=A_(N−j) for j>k. Necessary shadow sums S_i=Σ_j A_j Σ_a (−1)^a binom(j,a)binom(N−j,N−i−a) are nonnegative. A negative one excludes the state, hence ordinary double-sum QMOA, at that strength. The verifier recomputes every negative witness using Python Fraction. This is not a proof of any lower-strength nonexistence.

## Exact search

[literature-points.json](literature-points.json) and [CSV](literature-points.csv) contain the 170 point records in this batch. A higher-strength existence or lower-strength nonexistence implies the corresponding monotone conclusion at the queried strength. Unmatched tuples mean **not located in this selected point index**, not open or non-existent globally. For other families consult the main catalogue.

The previous research archives and DOI records are unchanged. Original catalogue compilation and verification script are associated with gexi; the mathematical source findings remain attributed to their authors. ChatGPT assisted with organization, mathematical checks, literature searches and archive preparation.

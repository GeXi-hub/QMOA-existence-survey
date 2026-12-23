# Second QMOA literature expansion — 23 December 2026

Curated by gexi. Source-level compilation and finite consistency checks, not additional original theorems or a global priority review.

## Pang, Zhang, Fei & Zheng (2021)

[Primary preprint, Appendix C Tables 3–5](https://arxiv.org/abs/2104.14745v1) · [Published paper](https://doi.org/10.1007/s11128-021-03040-0).

Table 3: 41 raw entries (24 runs); Table 4: 157 (36 runs); Table 5: 352 (72 runs). The row of Table 4 with conflicting dimension/state labels is excluded from the direct-report count. The remaining 543 entries give 519 distinct (strength=2, sorted dimensions) tuples. Nine already occur in the initial exact index, so 510 newly indexed tuples are directly source-reported. These counts deduplicate repeated tuples across tables, not across general infinite families. The previous 144 positive Table 2 records and 26 shadow nonexistence records remain.

For every accepted numerical entry, the following necessary conditions for a run-size r strength-two IrMOA and its pure state were checked exactly:
1. Each pair dimension product divides r.
2. Mixed-level Rao bound: 1+Σ(dᵢ−1) ≤ r.
3. Complement dimension on deleting the largest two dimensions is ≥r (row distinctness capacity).
4. Schmidt inequality for the largest two dimensions.

All 543 uncontested entries pass. These finite necessary tests establish internal consistency, not independent reconstruction of the paper's arrays.

### A source discrepancy, not a QMOA nonexistence result

The eighth data row of Table 4 (preprint PDF printed page 28) has d=1,e=7,…,13 in the left numerical columns (which encode one 4-level and n 3-level parties). The right-hand displayed state labels instead use n 2-level parties. A strength-two mixed array with 36 rows cannot have the latter parameters because 4·2=8 does not divide 36. We do not assert that those QMOAs are impossible; Table 3 and other sources can supply some with a different run size.

The intended numeric tuple (4,3^[n]), 7≤n≤13, does follow from the parent data in the Table 4 caption. The 36-row parent has a 12-level column and twelve 3-level columns; the latter block has minimum Hamming distance 8. For 7≤n≤12 retain n of its 12 qutrit columns and split the 12 symbols into a balanced 4-level label. For n=13 retain all 12 qutrit columns and split the 12-level label by the full factorial 4×3. Uniform pair projections are preserved: the old 12-level coordinate has uniform joint distribution with each retained 3-level coordinate, and splitting into (4,3) supplies uniform joint distribution of the new pair. The retained qutrit columns have distance at least 8−5=3, ensuring irredundancy after any two columns are deleted. Thus the seven correct numeric tuples are recorded as source-method deductions rather than pretending the conflicting source row is unambiguous. None was already in the prior exact index.

## Feng, Jin, Xing & Yuan (2023)

[Feng et al., arXiv:2305.12769](https://arxiv.org/abs/2305.12769). See the exact new entries, hypotheses, and individual source qualifications in the machine-readable catalogue. The source-method implications are treated separately from direct statements. Any detected error is recorded without inferring nonexistence from failure of a construction.

### Source-level mathematical audit of Feng et al. (author preprint v1)

The rank criteria in [Theorems 16](https://arxiv.org/html/2305.12769v1#Thmlemma16) and [19](https://arxiv.org/html/2305.12769v1#Thmlemma19) are sufficient under the indicated layer ranks; identifying the local bases with prime-level digit strings requires a bijection, not an isomorphism of additive groups. For the random-matrix argument, fix a prime p and a cut A, and write r = sum of the exponents on A and c = sum on its complement. A random r-by-c cross block has independent uniform entries. For each one-dimensional subspace of the left-kernel candidate space, the probability of being annihilated is p^(−c). There are (p^r−1)/(p−1) such subspaces. The rank-failure probability is therefore at most (p^r−1)/[(p−1)p^c]; summing this over all prime layers and k-subsets gives a valid sufficient test when strictly less than 1. No independence between different cuts is needed. Equivalently the exact matrix failure probability for r≤c is 1−∏_{i=0}^{r−1}(1−p^(i−c)). The exponent-only expression in Theorems 17 and 20 as printed in v1 is not a general probability upper bound. Their simpler large-prime Corollaries 18 and 21 do follow from the corrected test: under each per-prime balance, each cut failure is less than 1/(p−1), and the stated strict prime bounds make the summed failure less than 1.

For the five explicit source tuples selected here, the corrected upper bound has been independently recomputed with exact fractions, including all k-subsets and all prime layers. All are strictly less than one. The precise fractions are in the point evidence JSON/CSV and the checker. This establishes existence nonconstructively, not a stored explicit state matrix.

The elliptic place count in [Example 4](https://arxiv.org/html/2305.12769v1#Thmexm4) is inconsistent in the preprint: given trace t=2√q, trace over F_(q²) is t²−2q=2q, so #E(F_(q²))=q²−2q+1, and the degree-two count is (q²−3q+2√q)/2. For q=4 or q=9 this is 4 or 30, not 12 or 48. The (4,16^[12]) strength-five tuple is independently supported by the corrected graph rank-failure test; the (9^[4],81^[48]) strength-24 tuple is retained only as pending because its printed elliptic derivation fails and no alternate proof was established in this round. This is not nonexistence. The journal full text was not available for comparison, so every issue here is explicitly scoped to the author preprint v1.


## Evidence and testing

The live exact point subset now contains 692 entries (666 existence/source-method entries and 26 nonexistence entries). The CSV and JSON identify each row. Unmatched search results do not establish an open problem or nonexistence. General families are indexed separately. The public research register of 41 ordinary and five strengthened records and all historical releases and DOI records are unchanged.

[Numeric source table audit](pang-2021-tables345-audit.json) · [Exact verification](verify_literature_points.py) · [Point CSV](literature-points.csv)

ChatGPT assisted with organization, mathematical checks, literature search, and archive preparation. All literature results are attributed to the original authors; no independent proof audit of the whole paper is claimed.

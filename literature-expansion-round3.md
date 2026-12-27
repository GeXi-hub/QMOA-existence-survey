# Third QMOA literature expansion — 23 December 2026

Curated by gexi. The high-strength source-family index is additional literature coverage, not new original research results. All existing research statements, proof files, versions and DOI records remain unchanged.

## Pang, Zhang, Fei & Zheng (2021): Examples 5 and 6 and general Theorem 3.8

[Author preprint v1, complete supplementary information](https://arxiv.org/abs/2104.14745v1) · [Journal article](https://doi.org/10.1007/s11128-021-03040-0) · [2019 parent classified in Table 1 / Theorem 2.8](https://doi.org/10.1038/s41534-019-0165-8).

### Strength 3 (Example 5)

From the paper's irredundant twelve-level parent of length N=8 or N≥12, choose nonnegative integers a,b,c with 1≤a+b+c≤N and replace a coordinates by (6,2), b by (4,3), and c by (3,2,2). The resulting local dimensions are

`(12^[N−a−b−c],6^[a],4^[b],3^[b+c],2^[a+2c])`.

The N=8 formula yields 164 distinct tuples. All 34 displayed individual examples on PDF pages 24–25 were parsed with their exponents and verified against the formula; the other cases follow from the source's general formula. Nineteen were already present at the same strength, so 145 are added to the index. Higher N is retained as a general source family, rather than arbitrarily listing an infinite number of records. The twelve-level irredundant parent is credited to the source; this update does not independently recreate its full array.

### Strength 4 (Example 6)

The preprint gives six replacement patterns for eight 56-dimensional parent coordinates: (7,8), (7,4,2), (7,2,2,2), (14,4), (14,2,2), (28,2). Each split is a bijective product encoding. For nonnegative counts a,b,c,d,e,f with 1≤t=a+b+c+d+e+f≤8, the multiplicities for dimensions (2,4,7,8,14,28,56) are

`(b+3c+2e+f, b+d, a+b+c, a, d+e, f, 8−t)`.

This has exactly 3,002 count vectors, but only 2,078 distinct sorted dimension tuples. We transcribed all 3,002 entries from the preprint supplement (one-based PDF pages 36–59) using the typeset superscripts rather than ambiguous flattened strings. The complete multiset of tuple multiplicities exactly equals the derived formula; no inconsistent row was found in this supplement. Each distinct point links to its original page(s). These are reported historical results, not additional novel theorems.

### General strength (Theorem 3.8) and illustrative strength 5 and 6 points

Take a product d of distinct prime powers each at least 2k−1, form index-one length-2k arrays from degree-<k polynomial evaluation, including the point at infinity if necessary, and combine the field layers. A product-basis split of any original coordinate preserves k-uniformity: any k selected new coordinates occupy at most k original parties, whose reduced state is maximally mixed, and tracing unused factors retains this property. Equivalently the bijective replacement does not diminish row Hamming distances while preserving the relevant projections.

For k=5 take d=9×11 and split t=1,…,10 of the ten parent parties into (9,11). For k=6 use d=11×13 and t=1,…,12. These 22 tuple instances are derived from the published general theorem, not explicitly enumerated in the paper. The verifier checks every k-column subset of the appropriate evaluation arrays, including GF(7)/GF(8) for Example 6 and GF(9), F11, F13 for these illustrations: 2,492 finite-field full-rank checks in total. It also verifies every generated tuple's Schmidt and array capacity/divisibility conditions.

## Index and attribution

Four source-family/dependency catalogue records (L-755–L-758) carry 2,245 incremental exact points: 145 strength 3, 2,078 strength 4, ten strength 5 and twelve strength 6. The exact point set now contains 2,937 distinct dimension/strength keys. Point identifiers P-EX5-*, P-EX6-* and P-T38-* link individually to primary source evidence, family records and the precise dimension/strength lookup. Catalogue count remains separate from point count.

[Machine-readable source audit](pang-high-strength-audit.json) · [Point evidence CSV](literature-points.csv) · [Verification](verify_high_strength.py). The source PDF itself is not redistributed.

The coverage scanner identifies 48 additional statement/point/strength matches, all belonging to QMOA-026 and arising from twelve method-derived strength-six tuples at lower strengths 2,3,4,5. This is a method-derived overlap, not twelve explicit prior QMOA statements or 48 independent theorems. None of the newly indexed points creates a detected existence/nonexistence conflict. A finite scan does not settle global priority.

ChatGPT assisted with organizing research records, developing and checking mathematical arguments, developing and running verification programs, literature searches, and archive preparation. ChatGPT is not an author.

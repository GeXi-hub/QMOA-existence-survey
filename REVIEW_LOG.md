# Public review and maintenance log

## 2026-12-23 — Initial catalogue and maintenance setup

- Scope: 35 literature/source records, 39 ordinary archived research records, and 5 separate strengthened-property records from the existing public survey. These are records, not disjoint theorems or claims of novelty.
- The starting catalogue retains source notes and frozen links, including scope-dependent derivations and pending comparisons. No new theorem, parameter range, or source attribution was added in this maintenance update.
- Checked that the CSV and JSON contain the same 79 records in the same order, with unique IDs and required fields. The web interface uses the JSON catalogue and displays evidence qualifications.
- No fresh full-text literature audit or independent proof rerun is claimed by this infrastructure update. Future substantive changes should list exact sources, evidence checked, exclusions, affected IDs, and any verification that could not be performed.
- The contribution entry point and editorial method are now defined. External contributions incorporated through the new review process: none at initialization. The original literature authors and research attribution remain recorded per entry.
- Maintainer: gexi. No new research release or DOI.

For subsequent updates, include the date, changed IDs, exact source/version, status before and after, proof/check scope, remaining limitations, contributor credit, and link to the accepted issue or pull request where applicable.

## 2026-12-23 — Record navigation and citation tools

- Interface-only maintenance: stable record links, per-entry source/proof links, copyable citation references, and prefilled correction drafts. Initial-snapshot citations are offered only when the current row matches the archived snapshot; otherwise use the dated living reference and primary source.
- No catalogue records or IDs, mathematical statements, evidence classifications, source attributions, archived proofs or DOIs changed. No new proof or literature audit is claimed.

## 23 December 2026 — strength-three live increment

Updated QMOA-034 from 93 to all 121 admissible values at q=4 and general exact criterion v₃(q) ≠ 1; added QMOA-040 and QMOA-041 as sufficient ternary branches. [Proof, verification, and scoped coverage](https://github.com/GeXi-hub/QMOA-existence/blob/95329579949f794749c7caa02f83e84b8604d590/qmoa-dec23-strength3.md). 81 records (35 literature, 41 ordinary, 5 strengthened). Prior archived and initial catalogue snapshots preserved. No new DOI.

## 23 December 2026 — literature and parameter index expansion

187 additional source-linked literature records (17 rules/families, 144 explicit existence tuples, 26 exact shadow nonexistence tuples); 268 total records. [Primary-source review, limitations and replay](literature-expansion-dec23.md). Previous research entries and frozen snapshots unchanged.

## 23 December 2026 — second literature expansion

Added 532 records, including 510 reported strength-two points, seven corrected source-method points, one source discrepancy, and 14 Feng records. [Review and audit](literature-expansion-round2.md). 800 total, 692 exact points; historical research and DOI unchanged.

## 23 December 2026 — high-strength literature expansion

Four literature/source-dependency records L-755–L-758; 2,245 incremental exact points. All 3,002 Example 6 supplement entries reconcile to 2,078 unique strength-four tuples; 145 incremental Example 5 strength-three points and 22 explicitly method-derived strength-five/six test instances. See [source audit](literature-expansion-round3.md) and [verification](verify_high_strength.py). The initial 692-point coverage snapshot remains linked by its previous commit; the updated finite screen is provided separately. No original research statement, frozen archive or DOI was modified.

## 23 December 2026 — specialized research coverage audit

[Manual review](manual-coverage.md) of QMOA-028, 031, 032 and 038: 36 of 45 prime-layer-balanced m in the representative Q=5904 case now have explicit Feng-criterion witnesses; all 25 balanced m in Q=432 sample are method-derived, compared with 20 in the previous AG comparison. All 51 graph matrix certificates replayed across 3,150 cuts. This refines method coverage, not an explicit same-parameter priority classification. Theorems retain their stated hypotheses.

## 25 December 2026

Added QMOA-042–045 as recovered research records. Results 1–4 already registered; proposed ternary improvements 5–7 excluded from established existence pending full review. No changes to literature source records.

## 25 December 2026 (second increment)

Added QMOA-046–057 as recovered high-strength research records. Three prior results already registered; four broad proposals remain excluded pending review. Five corollaries and two strengthened cases included with parent proofs. No changes to literature source records.

## 29 December 2026

Backfilled the second sufficient assertion of QMOA-046, linked to [the fixed proof](https://github.com/GeXi-hub/QMOA-existence/blob/84680e5dfafaf76314a66d26a0c786bbe225a0a8/qmoa-dec29-partial-crt.md). Exact example reran successfully. Expanded the conservative point predicate without claiming global priority. Existing records and citations retained.

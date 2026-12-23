# Catalogue scope and editorial method

This is an independently maintained living catalogue of heterogeneous QMOA existence under the double-sum convention, curated by gexi. It is inspired by the evidence-led maintenance practices of [Open Quantum Problems](https://openquantumproblems.com/about), not a branch or endorsement of that project.

## Evidence and scope

The public catalogue preserves the current source and qualification fields. It distinguishes:

- Directly stated existence results in primary sources.
- Consequences of published state, array or code constructions: the exact conversion and additional hypotheses must be recorded.
- Archived research, scoped candidates and internal corollaries: a proof may establish existence without establishing publication priority.
- Supporting bounds or methods, partial evidence and unresolved checks: no affirmative existence or nonexistence conclusion is inferred from such a record.
- Stronger row properties: these are separate from ordinary double-sum existence. A claim under a single-sum, orthogonality, distinctness, support, or rowwise-uniformity convention must not be substituted for a different definition.

The initial catalogue is a reviewed collection, not an exhaustive worldwide survey or an independently refereed publication. The historical review notes and frozen archived proofs are linked rather than silently rewritten. A missing record, failed construction, or upper bound cannot by itself establish nonexistence.

## Review workflow

1. Record a precise proposed statement, dimension tuple or family, strength and definition, with a fixed primary-source link (paper version, DOI or commit).
2. Read the relevant source in full when available; check authors, chronology, exact theorem, hypotheses and conventions. If full source access or a decisive proof check is missing, retain that limitation and do not promote the record to confirmed coverage.
3. Compare the conclusion and provenance with existing catalogue records. Verify each mathematical implication and inspect or rerun available certificates where practical. Distinguish exact rechecks from source-only reading and from author-reported checks; do not describe numerical evidence as an analytic proof or use a formal-verification label without a linked formalized statement.
4. Record the checks, limits, exclusions, attribution and any corrections in a dated public review entry. Keep external contributions pending until reviewed. A curator approves material changes; inclusion is not journal peer review.
5. Change only the affected rows in the JSON and CSV, the human-readable summary, and review records. Stable IDs remain stable. Check consistency and links; confirm the Pages deployment. The website reads the live JSON catalogue directly. Frozen research archives and version DOIs remain unchanged.

Contributions are welcome via [the contribution guide](CONTRIBUTING.md). Cite primary sources and exact versions, not the catalogue as a substitute for mathematical evidence.

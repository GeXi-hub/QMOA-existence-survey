# Contributing to the QMOA existence survey

We welcome missing primary references, precise existence claims, corrections to catalogue rows, parameter comparisons and proof or certificate improvements. Please open a [GitHub issue](https://github.com/GeXi-hub/QMOA-existence-survey/issues/new) or propose a focused pull request.

## Information for a submission

- Catalogue ID (if applicable) and contribution type: reference, correction, new result, evidence, or stronger property.
- Precise mathematical statement: number of parties, local dimensions, strength, row count if relevant, and the definition used.
- Source with a fixed DOI, arXiv version, or repository commit; include exact theorem/lemma number and hypotheses.
- Distinguish a directly stated result from a derivation. Include the proof or an accessible link and the precise comparison with previously recorded results.
- Verification program, certificate, formalization, or known limitations if applicable; describe exactly what was checked.
- Author and contributor attribution, relevant AI assistance, and redistribution permission for any material actually shared. Links to the original source generally suffice.

Do not post confidential or unpublished material without permission. A new issue is a proposal, not an accepted result or priority determination. The curator reviews exact statements and evidence before inclusion and credits accepted contributors in the review log. No submission is required to pay a fee.

## Changes to machine-readable data

Keep IDs stable and update both `catalog.json` and `catalog.csv` consistently. Record the source and any assumptions or unresolved comparisons. Run `python validate_catalog.py` before proposing a data change. This checks the data structure and correspondence, not the mathematical truth or publication priority.

No ZIP or new DOI is needed for routine survey updates.

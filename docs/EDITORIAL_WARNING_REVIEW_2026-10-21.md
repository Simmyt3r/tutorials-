# Editorial Warning Review and Resolution Register

**Updated:** 22 October 2026. **Status:** PARTIAL REVIEW. This document must not be represented as clearance of all nine historical warnings.

## 1. What "nine preliminary warnings" actually means

The October 20 TODO refers to **nine preliminary editorial warnings**, but the original diagnostic JSON and its individual module IDs are not included in the repository tree. Since the reference is only a historical count, it would be misleading to say that all nine are now closed or that all nine referred to specific capstone files.

A later dynamic scan may have a different count after many new tutorials. **Do not compare raw counts without recording commit SHA, checker version and exact flagged modules.**

## 2. Targeted review already performed

Forty-six existing capstone/practical-gate manuscripts were inspected for clear assessment headings and obvious worked-answer/check headings, rather than assuming an English keyword somewhere in the prose was sufficient. Three had weaker answer-heading discoverability and received clearly named worked examples:

| File | Review finding | Editorial decision | Classroom/tool verdict |
| --- | --- | --- | --- |
| [DSC-C](../tutorials/DSC-C.md) | Six-row checkpoint was present, but not clearly titled as model answer | Added explicit worked answer and methodological limits | NOT RUN |
| [FG](../tutorials/FG.md) | Foundation gate had assignments/rubric but no separately named example solution | Added budget and process example with arithmetic | NOT RUN |
| [SFT-C](../tutorials/SFT-C.md) | Strong assessment rules but no dedicated hypothetical worked response | Added ethical blocker/scope/closeout example | NOT RUN |

This is a targeted heading-and-explanation review only, not a full line-by-line rights, accuracy or pedagogy certification for all 46.

## 3. A reproducible current-warning report

Run from checked-out repo root:

~~~sh
python scripts/audit_curriculum_nodes.py --strict --output reports/curriculum-node-audit.json
python scripts/review_editorial_flags.py --output reports/editorial-flags.json
python scripts/check_tutorial_integrity.py --strict --output reports/tutorial-integrity.json
python scripts/build_curriculum_manifest.py --strict --output reports/curriculum-manifest.json
~~~

GitHub Actions workflow [tutorial-integrity.yml](../.github/workflows/tutorial-integrity.yml) creates reports as uploaded artifacts when it runs successfully. The successful [22 October run](https://github.com/Simmyt3r/tutorials-/actions/runs/39783801142) passed 26 unit tests, passed all 25 Sacred local mini-cloud smoke checks, and reported 561 tutorial files, 561 graph IDs, zero missing files, zero stale pointers, zero structural errors/warnings and zero editorial flags across 586 documents (561 main + 25 Sacred). The historical nine warnings remain a separate unresolved reconciliation because their original IDs/report were not preserved.

A reviewer must: identify each current warning by ID and commit; inspect the lesson; decide **fix, intentional exception or deferred with owner**; document rationale, location and retest; then re-run report. It is wrong to rewrite the checker solely to hide a valid warning.

## 4. Release consequence

- **Three improved written capstones:** editorial headings and examples added, not user-tested.
- **Other historical warning IDs:** cannot be reconstructed reliably from a count alone; comparison with current reports still required.
- **Current structural/node scan:** successful run 39783801142 confirms 561/561 graph IDs resolve, no stale pointers remain, all 25 Sacred local labs pass, and the current heading-based editorial scan has zero flags across 586 documents after recognizing valid prerequisite labels and correcting Z01/Z06. This still does not certify full technical accuracy or classroom readiness.
- **Required closure:** named reviewer signs each remaining warning decision, and high-stakes content gets specialist review.

**Status:** The current automated editorial scan is clean, but the TODO item about nine historical warnings remains **open** because its original module IDs and report cannot be reconstructed from the count alone. Do not equate a clean current scan with proof that those historical findings were individually closed.

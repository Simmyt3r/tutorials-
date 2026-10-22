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

GitHub Actions workflow [tutorial-integrity.yml](../.github/workflows/tutorial-integrity.yml) creates reports as uploaded artifacts when it runs successfully. The successful [22 October run](https://github.com/Simmyt3r/tutorials-/actions/runs/39782716966) passed 21 unit tests and reported 561 tutorial files, 561 graph IDs, zero missing files, zero stale pointers, and zero structural errors/warnings. The editorial scanner separately flagged 24 current heading/prerequisite items for human triage; this is not the same as the nine historical warnings.

A reviewer must: identify each current warning by ID and commit; inspect the lesson; decide **fix, intentional exception or deferred with owner**; document rationale, location and retest; then re-run report. It is wrong to rewrite the checker solely to hide a valid warning.

## 4. Release consequence

- **Three improved written capstones:** editorial headings and examples added, not user-tested.
- **Other historical warning IDs:** cannot be reconstructed reliably from a count alone; comparison with current reports still required.
- **Current structural/node scan:** successful run 39782716966 confirms 561/561 graph IDs resolve and no stale pointers remain. The heading-based editorial scan produced 24 current flags across 561 lessons; the artifact exists, but those flags still require human review.
- **Required closure:** named reviewer signs each remaining warning decision, and high-stakes content gets specialist review.

**Status:** The TODO item about nine historical warnings remains **open** pending a current full report and documented resolutions. This honesty matters more than manufacturing an immaculate dashboard.

# Contributing to Tutorials

Improve one concrete learning outcome at a time. The [curriculum graph](tutorial%20graph.md) defines the roadmap; [TODO](TODO.md) records authoring and review work. Check existing lessons in the [catalogue](docs/LESSON_CATALOG.md) before adding a new ID.

## Report an unclear or incorrect step

Include the lesson ID and heading, your platform/tool version, the last successful step, the expected result, the actual result and a minimal fictional input. Redact screenshots and logs. Say whether the problem affects a guided example, independent task or answer key. Never include passwords, recovery codes or real learner records.

## Author or revise a lesson

1. Use a separate branch and a stable ID under tutorials/. Keep a lesson's existing ID when correcting it.
2. Start from [TUTORIAL_TEMPLATE](TUTORIAL_TEMPLATE.md). Replace every prompt with actual content.
3. Declare prerequisites as links in a **Prerequisites:** field. Check that the learner can reach them without a cycle.
4. Show a specific finished artifact. Provide complete starting data and steps with checkpoints.
5. Add a changed-data independent task, a usable worked answer and subject-specific knowledge checks.
6. Explain common failures, safe recovery, accessibility and offline options.
7. Record sources, tool/version assumptions and what was actually tested.
8. Update the graph, TODO and lesson catalogue if coverage or navigation changed.

A lesson title and a checklist of sections do not establish teaching quality. For example, a threat-model exercise needs a worked risk table and permission decisions; an HTML assignment needs enough sample markup to check its structural requirements.

## Local verification

From the repository root, with Python 3.11 available:

~~~bash
python -m unittest discover -s tests -p "test_*.py" -v
python Sacred/lab.py check
python scripts/audit_curriculum_nodes.py --strict --output reports/curriculum-node-audit.json
python scripts/check_tutorial_integrity.py --strict --output reports/tutorial-integrity.json
python scripts/build_curriculum_manifest.py --strict --output reports/curriculum-manifest.json
python scripts/review_editorial_flags.py --output reports/editorial-flags.json
~~~

These commands use the repository's existing checks. Inspect reports and fix real failures rather than suppressing them. The [workflow](.github/workflows/tutorial-integrity.yml) runs structural checks and retains report artifacts. A green workflow does not prove that vendor interfaces, assistive technologies or classroom tasks were tested.

For changed runnable examples, execute them in the documented environment when available. Keep exact inputs, commands, expected/observed results and versions. If execution is unavailable, record NOT RUN and explain the remaining check.

## Review before opening a pull request

- The explanation teaches the specific subject, and terminology is defined before use.
- The guided example and independent answer agree with their stated requirements.
- Links resolve, diagrams render and text alternatives convey their meaning.
- Tool steps and prerequisites match the documented platform and access requirements.
- Practice data, screenshots and copied assets follow the [rights and data policy](docs/CONTENT_RIGHTS_AND_PRACTICE_DATA_POLICY.md).
- Review and learner-testing claims have evidence in the [assessment record](docs/ASSESSMENT_EVIDENCE_TEMPLATE.md).

Describe the learner problem, what the learner can now do, files changed, checks performed and remaining limitations. Keep authoring, technical review, actual tool execution and novice observation as separate evidence. Do not mark unperformed reviews complete.

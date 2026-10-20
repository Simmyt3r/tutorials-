# WEB06: Git, Tests, Release Decisions and Web Maintenance

**Module ID:** WEB06  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB05](WEB05.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Use Git and manual browser checks safely to produce, explain, troubleshoot and verify a tangible learning artifact.  
**Tool/version:** Follow the linked official documentation for the installed version; no local tool session was run by the author in this commit.  
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

A web app that ran once on a developer laptop can still break when hosted or updated. Revision history, repeatable checks, secure deployments and maintenance records separate a demo from a dependable release.

**Completed example:** After the guided exercise you should have a specific reproducible artifact, plus an evidence table showing what actually happened. Do not mistake expected output for an observed result.

## 2. Learning outcomes

After this lesson the learner should be able to:
1. Explain at least four key terms without reading definitions aloud.
2. Follow the supplied example on a permitted device or correctly trace it on paper.
3. Predict and assess a changed-data variation.
4. Document one failure, one recovery path and what has or has not been tested.
5. Present the work accessibly without exposing private information.

## 3. Visual workflow

~~~mermaid
flowchart LR
 A["Safe starting information"] --> B["Prepare Git and manual browser checks"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Version control | Tracked change history |
| Test case | Input and expected outcome |
| Regression | Old function breaks after change |
| Deployment | Publish a build |
| Rollback | Return to known-good version |
| Maintenance | Ongoing checks and repairs |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web06-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~text
SYNTHETIC release checklist
Revision: demo-v1 (not an actual Git commit)
Title appears | Expected yes | Observed NOT RUN
Keyboard link  | Expected yes | Observed NOT RUN
320px layout   | Expected no overflow | Observed NOT RUN
Decision: BLOCK release until essential checks are observed
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Write three requirements for a fictional events information site: correct heading, operable link and responsive content.
2. Create a release checklist with columns Test, Expected, Observed, Environment, Status (PASS/FAIL/NOT RUN), Owner.
3. Before tracking changes, check the project has no credentials, private records, student identifiers, unlicensed media or accidentally bundled .env files.
4. Use an authorized local Git practice repository. Review git status, git diff and intended changes before staging/committing.
5. Design tests for first load, keyboard link, empty-input response, narrow width, CSS load, missing link, browser console and accidental script disablement.
6. Perform any tests available on your own device, recording actual output. A green build is not evidence that every browser interaction works.
7. Create a deployment decision identifying exact source revision, responsible approver, site ownership, data classification and permission to publish.
8. If approved hosting is accessible, release a safe static demo and verify the actual live URL; otherwise label deployment NOT RUN.
9. Explain safe rollback to a previous tested revision and what would trigger it. Do not overwrite unrelated commits or publicly expose secrets.
10. Schedule link checks, updates, backup-restore drills, accessibility spot checks and timely removal of outdated demo deployments.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

A patch makes the keyboard focus disappear but fixes a spelling error. Should it ship? Propose a repair and regression test.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Produce an eight-test release packet and two-week maintenance plan for a fictional campus events page. Include rollback trigger, evidence, code-review step, unresolved issues and release decision.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

A critical keyboard failure blocks release; restore visible focus, retest keyboard operation and neighboring controls. A deployment claim requires observed public behavior, not just a checklist or successful build.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Last-minute change not reviewed | Release pressure | Return to change review and tests. |
| Old version appears | Wrong URL/commit or caching | Compare actual deployment and source revision. |
| Credentials accidentally tracked | Sensitive file in Git history | Stop, rotate secrets and report exposure. |
| Rollback only described | No actual reversal observed | Label NOT RUN until tested safely. |

**Prerequisite recovery:** Revisit [WEB05](WEB05.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

## 12. Transfer to a realistic mini-project

A fictional community training centre asks you to perform the same type of task with new sample information. Identify a user goal, a measurable expected result, one error case, one accessibility adjustment and one privacy safeguard. Produce a short acceptance checklist. If the actual software is unavailable, mark the mini-project as conceptual rather than completed.

## 13. Assessment rubric: 30 points

| Observable criterion | Points |
| --- | ---: |
| Correctly explains tool and vocabulary | 5 |
| Follows safe setup and permission requirements | 5 |
| Completes guided example or labels simulation | 5 |
| Independently adapts to new data | 5 |
| Documents expected/observed tests and a repair | 5 |
| Submits readable, accessible, privacy-safe evidence | 5 |
| **Total** | **30** |

**Suggested written mastery:** 24/30. Essential privacy/authorization failures prevent clearance regardless of score. A paper-only learner can show conceptual readiness but cannot claim a verified application skills badge.

## 14. Five questions with model answers

1. **What is regression?** A previously working function failing.
2. **Does build success prove usability?** No.
3. **What is release gate?** Evidence needed before publishing.
4. **Does rollback fix leaked secrets?** No; rotate credentials.
5. **What is maintenance?** Continuing checks and repairs.

## 15. Printable, low-data and accessibility adaptation

Write eight fictional expected-vs-observed test rows; include release decision and three risks, without inventing execution results.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [WEB05](WEB05.md).  
**Next in reverse-authoring queue:** WEB05 (verify the relevant lesson exists before linking).  
**Official reading:** https://docs.github.com/en/get-started/using-git/about-git  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

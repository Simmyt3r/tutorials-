# WEB-T04: Create a GitHub Repository, Branch and Pull Request

**Module ID:** WEB-T04  
**Track / level:** Web Development, independent practical software lab · Level 4  
**Audience:** Beginners who have completed the linked foundation lessons. The authoring order is deliberately reversed; first-time learners should progress from WEB01 fundamentals when those lessons become available.  
**Prerequisite lessons (authored):** [NET05](NET05.md), [QAE-T04](QAE-T04.md)  
**Practical outcome:** Complete, verify and explain one safe GitHub web interface workflow.  
**Estimated time:** 3–5 hours including independent work  
**Required environment:** GitHub web interface on an owned or authorized account/device; paper simulation if unavailable.  
**Cost / access:** Check current official access, licensing and download requirements before installing; no purchase is necessary to complete paper practice. Internet or suitable desktop may be required for real tool mastery.  
**Status:** Authored Markdown; actual software execution and beginner classroom validation **NOT YET VERIFIED**.  
**Last tested / version:** Not yet independently tested against a live tool version; use current official documentation.

## 1. Why this matters and what finished work looks like

Two learners need to improve the same course handout. Emailing files back and forth causes overwrites. GitHub provides a shared place to propose and review changes with a visible history.

**Finished learner artifact:** A repeatable, recorded practice workflow showing setup, input, observed output (or clearly labelled NOT RUN), at least one error case, an independent variation and a privacy check. Copying a command is not proof of having run it.

## 2. Observable learning goals

By the end, you should be able to (1) explain what GitHub web interface does in plain language, (2) complete or accurately trace the guided workflow, (3) test a changed-data scenario independently, and (4) distinguish an actual passing observation from a proposed or simulated result.

## 3. Workflow diagram

~~~mermaid
flowchart LR
 A["Authorized practice data and prerequisites"] --> B["Prepare GitHub web interface environment"]
 B --> C["Perform guided workflow"]
 C --> D["Observe and verify output"]
 D --> E["Try independent variation"]
 E --> F["Record evidence and clean up"]
~~~

**Text alternative:** First select fictional or authorized practice data, prepare the tool, perform the procedure, verify real outputs, repeat on different data, and document errors, cleanup and learner evidence. A blocked installation leads to labelled paper practice, not a fabricated pass.

## 4. Five terms in plain English

| Term | Meaning |
| --- | --- |
| Repository | Project containing files and their history |
| Commit | Saved snapshot of changes |
| Branch | Independent line of work |
| Pull request | Proposed change for review before merging |
| Merge | Combine an approved change into target branch |

**Checkpoint:** Before touching a device, explain to a partner where the input starts, what changes, and what observable result would prove the attempt.

## 5. Safe starting conditions

- Work with practice data only. No real student details, passwords, tokens, payment records, private client files or unauthorized services.
- Confirm tool availability, current installation requirements, free or paid limits, accessibility and administrative permissions. Public URLs and actual tool output must be recorded from observation.
- Create a folder or notebook named `web-t04-lab`, with `README.md`, `test-log.md` and any synthetic working files. For an Android-only learner, the printed workflow is useful conceptual practice but **does not certify hands-on competence**.

## 6. Guided hands-on walkthrough

1. Sign into a GitHub account you are allowed to use. Review privacy and subscription settings; use a private practice repository if appropriate, and do not require a paid feature.

2. Choose **New repository**, name it `practice-handout`, choose appropriate visibility, enable a README, and create it. Do not use a real organization name without permission.

3. Open `README.md` on the main branch and read its content. Find the commit/history area, if available, to identify the starting state.

4. Using the branch selector, create a branch named `add-class-rules` based on main. Verify the active branch name before editing.

5. On this branch create a Markdown file `RULES.md` containing:

   ~~~md

   # Class rules
   1. Ask before sharing someone's work.
   2. Name the file clearly.
   3. Save a copy before editing.

   ~~~

6. Commit the new file to `add-class-rules` with a factual message such as `docs: add practice class rules`. Check that main still lacks the new file before merging.

7. Open a pull request from `add-class-rules` into main. Give it a title, short summary and test evidence: `Reviewed heading and three rules manually` only if you actually checked those items.

8. Review the **Files changed** tab. Check for unintended files, private information, typo and Markdown rendering. If a reviewer is required, use only authorized participants.

9. Merge only after you have permission and a satisfactory review, then confirm `RULES.md` appears on main. Some repositories protect main or forbid merging; document BLOCKED rather than bypassing a rule.

10. Write a short reflection: which branch changed, which commit introduced the file, whether review happened, whether it was merged and how you would revert an error. Avoid inventing a PR link.

**Evidence format (copy to `test-log.md`):**

| Test | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- |
| Main flow | Result described above | Fill only after testing | PASS / FAIL / NOT RUN | Redacted output or explanation |
| Error case | Relevant failure or rejection | Fill after testing | PASS / FAIL / NOT RUN | Redacted output |
| Cleanup | Own test process/data stopped or removed as appropriate | Fill after testing | PASS / FAIL / NOT RUN | Safe confirmation |

## 7. Guided variation with two checks

Propose a second branch `clarify-rule-two` that rewrites rule 2 into a specific instruction. Compare changes rather than uploading an entirely different `RULES.md` blindly.

**Checkpoint A:** Predict the result *before* performing the variation. **Checkpoint B:** Compare the actual result with the prediction, then explain any mismatch. Record `NOT RUN` if you could not access the tool.

## 8. Independent changed-data assignment

Create a fictional library-guidelines repository with README, one feature branch, a Markdown file, a factual commit message and a PR proposal. Provide URLs if actually created, or a clearly labelled offline simulation with an unmerged status.

**Submission:** Your own safe source text, short procedure, one Mermaid or handwritten flow diagram, expected-vs-observed test table, troubleshooting note, version/environment if known, and a short explanation in your own words. Do not copy another learner's evidence.

## 9. Model answer and verification standard

A valid submission shows work on a non-default branch, a proposed PR with the intended base/head and a review record. Merge is optional when the learner lacks permission; falsely claiming merge is not acceptable.

**A good answer distinguishes:** expected behavior from observed behavior; a successful command from a usable product; a paper plan from verified software operation. All marked evidence should be reproducible by an assessor where access permits.

## 10. Common mistakes and recovery

| Problem | Likely cause | Recovery |
| --- | --- | --- |
| File added to main directly | Wrong branch selected | Stop and assess whether a corrective branch or revert is needed. |
| PR shows unrelated files | Wrong base or unrelated changes | Review comparison and branch history before proposing merge. |
| Secret pasted | Sensitive data committed | Remove exposure, rotate secrets and notify owner; hiding PR is insufficient. |
| Merge button disabled | Branch protection or permission | Respect policy, request authorized review, report BLOCKED. |

Revisit [NET05](NET05.md), [QAE-T04](QAE-T04.md) when the problem is a missing foundational concept. For limited hardware, accessibility needs or unavailable subscriptions, use the printed alternative and arrange supervised tool practice rather than circumventing restrictions.

## 11. Transfer mini-project

Imagine a **fictional training centre** adopting this workflow for one small, clearly bounded service. Change names and task values, draw the process, identify one failure that could harm users, state one privacy safeguard, and write two observable acceptance tests. Submit a working artifact when available; otherwise label the work as design-only.

## 12. Assessment rubric (30 marks)

| Criterion | Points | Evidence |
| --- | ---: | --- |
| Accurate tool purpose and vocabulary | 5 | Explains five terms with examples |
| Safe setup and permission boundaries | 5 | Documents device/access and scope |
| Guided workflow | 5 | Reproducible steps with honest run status |
| Independent variation | 5 | Changed inputs, predicted and checked outputs |
| Testing and troubleshooting | 5 | Error case, cause, recovery and evidence |
| Clear, accessible documentation | 5 | Diagram text alternative, privacy and organized files |
| **Total** | **30** | **Suggested written mastery: 24/30** |

**Important:** A paper-only submission can demonstrate conceptual readiness but **cannot** earn a verified practical tool-operation badge. An unsafe exercise fails the essential safety gate regardless of numeric score.

## 13. Five quick questions with answers

1. **Question:** What is a branch?
   **Answer:** A separate line of changes.
2. **Question:** What is a PR?
   **Answer:** A proposed set of changes for review.
3. **Question:** Is a commit a complete review?
   **Answer:** No.
4. **Question:** Why inspect Files changed?
   **Answer:** To catch unintended changes and private data.
5. **Question:** Should a learner bypass required approval?
   **Answer:** No.

## 14. Recap and related modules

You practised setup, a concrete tool workflow, changed-data verification and honest reporting. **Published prerequisites:** [NET05](NET05.md), [QAE-T04](QAE-T04.md).  
**Related next authoring-queue lesson:** [WEB-T03](WEB-T03.md). For learner progression, follow WEB01 → WEB06 before selecting tool labs.  
**Official documentation:** https://docs.github.com/en/pull-requests/collaborating-with-pull-requests  
**Curriculum:** [Full tutorial graph](../tutorial%20graph.md) · [Work tracker](../TODO.md)

## 15. Printable / low-bandwidth practice sheet

Draw main → practice branch → proposed PR → review → permitted merge. Write the exact three Markdown rules and a suggested PR summary.

Write an expected result, one possible error, a recovery action and whether the practice was demonstrated physically or only on paper.

## 16. Author verification record

- [x] Authored a complete example, independent changed-data task, answers, diagram and text alternative.
- [x] Used fictional or explicitly authorized data and documented safety boundaries.
- [ ] Real tool execution on stated software/device version (not performed here).
- [ ] Independent beginner usability and accessibility classroom review (pending).
- [ ] Formal educational/technical reviewer sign-off (pending).

**Editorial status:** Written tutorial, **not verified implementation or classroom-tested completion**.

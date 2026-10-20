# PM-T02: GitHub Projects: Link Issues, Status Fields and Milestones

**Module ID:** PM-T02  
**Track:** Product and Project Management · L4  
**Prerequisites:** [PM03](PM03.md), [DEV01](DEV01.md)  
**Outcome:** Make a testable product-management artifact from a real user task or honest fictional brief.  
**Duration:** 3–5 hours  
**Status:** Authored Markdown, not yet tested with a novice class, real user research or named software edition.  
**Practice ethics:** No live team/production mutations, invented accounts, real private data or fake outcomes.

## 1. Why beginners need this

Planning protects learners from building a large system before they know what problem it should solve. Each task starts with an understandable job, names evidence limits, and requires a decision someone else can review.

## 2. Process diagram

~~~mermaid
flowchart LR
 A[Owned sample repository]-->B[Open issues]
 B-->C[Add issues to Project]
 C-->D[Set status and owner]
 D-->E[Review PR/test evidence]
 E-->F[Close with acceptance proof]
~~~

**Text alternative:** Start with a user need, write requirements and ownership, test a small solution, and document evidence and changed decisions instead of treating intentions as shipped results.

## 3. Vocabulary

Issue records problem/work; pull request proposes source changes; project organizes items and fields; milestone groups a planned delivery; assignee owns action; status field represents workflow; CI checks automated rules, not full user acceptance.

## 4. Practical walkthrough

1. Use a repository you control or an instructor-provided sandbox. GitHub Projects permissions and field menus vary by organization policy; no one should mutate an active production roadmap for practice.
2. Create or draft three safe GitHub Issues in a practice repository: Add guide page, Add print link, Test keyboard focus. Do not include real credentials, security-sensitive private logs or personal data.
3. For each issue write user story, Given/When/Then acceptance, label, suggested owner and link to relevant mock task. Avoid assigning real colleagues without permission.
4. Open a Projects workspace in your account/org if permitted, create a practice table or board and add the three issues. Confirm whether your version offers status field, iteration and custom properties.
5. Make status options Todo, In progress, In review, Done. Explain that Project status is not necessarily synchronized with real deployment or test evidence.
6. Set due/iteration/priority only with agreed team policy; document estimated duration as hypothesis. Project custom fields can differ and some features are permission-limited.
7. Make a fake dependency: print link depends on completed guide. Use issue links/blocked-by references if supported, otherwise description.
8. Walk a sample review: work submitted via PR, checks run, accessibility acceptance reviewed; **only then** update issue Done where actually satisfied. A green CI build alone cannot guarantee usability.
9. Create a milestone for practice release v0.1 with issues if supported and inspect open/closed counts. Do not infer code deployment from issue closure.
10. Review project/repo visibility, role permissions and removal of training artifacts after exercise. Document observed vs planned controls and links.

## 5. Repeat with help

GitHub Issue is closed with green CI but keyboard focus untested. Explain why Done may need acceptance review and how to document the gap.

## 6. Independent exercise

Create or paper-plan five connected issues with a Project board, status field, two priorities, one blocking dependency and a release milestone for a fictional tutorial portal.

**Submit:** An editable requirements/board/report artifact or explicitly simulated worksheet, acceptance and permissions notes, with all observations classified as actual or planned.

## 7. Worked solution

Valid workflow connects actual issues to project items, preserves acceptance criteria and does not conflate issue closure with production release.

## 8. Troubleshooting

No project permission → paper plan; private issue details in public repo → stop; unreviewed PR merged → quality gate; status auto-updates unexpectedly → inspect rules.

## 9. Five checks with answers

Issue vs PR? Task vs source proposal. Does passing CI prove UX? No. Can project board be private? Depends settings, review. Milestone means? Group release work. Who approves scope? Assigned owner.

## 10. Assessment rubric

| Category | Points |
| --- | ---: |
| Core principles | 5 |
| Guided or explicitly simulated work | 5 |
| Independent changed context | 5 |
| Correct deliverable/evidence | 5 |
| Recovery and review | 5 |
| Stakeholder ethics and documentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Completion of a project plan cannot be represented as actual deployment or participant-validated outcome.

## 11. Offline and accessible pathway

Use labelled index cards and a plain-text task register if Trello/GitHub Projects/Notion are unavailable. Give every colour-coded state a written name and every diagram a text alternative. Online actions are NOT RUN until performed.

## 12. Next and trusted reference

**Next:** [PM-T03](PM-T03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects

**Editorial boundary:** No actual stakeholder acceptance, app release or software-account changes were executed to produce this text.

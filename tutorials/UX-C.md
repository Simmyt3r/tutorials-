# UX-C: Capstone: Redesign an Unusable Workflow and Test the Prototype

**Module ID:** UX-C  
**Track/level:** UX User Experience & Interface Design · L4 capstone  
**Prerequisites:** [UX01](UX01.md), [UX02](UX02.md), [UX03](UX03.md), [UX04](UX04.md), [UX05](UX05.md)  
**Outcome:** Design an observable, accessible and ethical user task.  
**Estimated time:** 8–12 hours  
**Access:** Pen/paper, Markdown or approved prototyping software; no account required for concepts.  
**Status:** Authored writing; real participant testing and platform-specific execution pending.

## 1. Why this matters and vocabulary

**UX capstone:** integrated research/design evaluation. **Baseline:** initial design status. **Heuristic:** usability principle. **Prototype:** non-production interactive model. **Acceptance criteria:** observable outcomes. **Evidence log:** executed/not-run findings.

A visual design is a hypothesis about usability until real users can perform the task. Fictional personas and observations in these lessons are examples, not empirical findings.

## 2. Task diagram

~~~mermaid
flowchart TD
 A[Research problem]-->B[Journey and IA]
 B-->C[Wireframe and prototype]
 C-->D[Accessibility review]
 D-->E[Task testing]
 E-->F[Iteration with honest result]
~~~

**Text alternative:** Trace the user's task and the study/design steps through a verifiable outcome. Failure or ambiguity leads to a documented correction rather than an invented pass.

## 3. Full guided exercise

1. Choose a fictional problem: a learner cannot find SIWES report request status because a mock app has scattered menu links. Do not obtain any live student record.
2. Define user profiles and research assumptions; plan a consent-based needs inquiry. When no one was interviewed, label persona and pain points hypothetical.
3. Draw initial mock sitemap and a journey from landing through request and tracking. Identify errors: action hidden behind unrelated tab, no clear confirmation, broken Back and confusing Cancel.
4. Design a revised site tree with Services → SIWES Help and My Requests → Track, plus Support. Draw happy and failed paths with recovery.
5. Create at least four wireframes: landing, request, review, receipt/tracking. Define button roles, reusable typography/spacing tokens and text for empty/loading/error/success states.
6. Connect screens in a permitted prototype application or paper arrows. A prototype is not proof the actual platform was repaired.
7. Write accessibility inspection checklist: labels, keyboard focus, visible states, 200% zoom, contrast measurements when available, error messaging and low-data route.
8. Set independent test tasks: submit a synthetic request and later find its pending status; record pass only for actual observed attempts without prompts.
9. Prepare six-test plan covering normal, missing field, duplicate request, narrow mobile, keyboard-only and interrupted network. Mark each NOT RUN until executed and documented.
10. Show a hypothetical issue and design correction clearly labelled simulation. Document change reason, owner and retest plan.
11. Deliver README, research plan, sitemap, wireframes, working prototype if available, test table, accessibility notes, rights notice and release decision. Do not claim real learner usability or production security without tests.

## 4. Instructor-led variation

Simulate a pending request whose label is shown only as a yellow dot. Replace with Pending review text and help route. What user uncertainty is removed?

## 5. Independent exercise

Build a second full mock redesign for a campus marketplace dispute flow, with five screens, failed payment/no-refund false claims avoided, research plan, task measures, accessibility and user-test protocol.

**Submit:** Written design and/or authorized tool file, usability hypothesis, expected outcomes, test records clearly marked actual or simulated, and accessible alternative.

## 6. Worked solution and checks

Best result aligns problem, tasks, journey, prototype and evaluation. It keeps all examples fictional and separates authored design from successfully tested software; no one can award production pass without actual deployment/authorization testing.

## 7. Mistakes and how to fix them

Personas invented but called real -> relabel; no user status after submit -> add receipt; links not wired -> record nonfunctional; accessibility score assumed -> run manual checks; revision without retest -> pending.

## 8. Five check questions with answers

What drives redesign? Evidence and user task. Does pretty UI prove usable? No. What is baseline? Initial condition. When is test PASS? When executed and observed. Does prototype fix live site? No.

## 9. Marking rubric

| Criterion | Points |
| --- | ---: |
| User problem and ethical research plan | 15 |
| Journey, IA and error handling | 20 |
| Reusable wireframes/prototype | 20 |
| Accessibility and inclusive alternatives | 15 |
| Test protocol and evidence | 20 |
| Revision/limitations and handoff | 10 |
| **Total** | **100** |

**Suggested threshold:** 80/100 with no misleading usability-test or data-privacy assertions.

## 10. Offline/accessible approach

Arrange labelled paper screens and ask a peer to interpret the sequence only with permission. This exercise supports reasoning but cannot prove a deployed interface works or that screen-reader interaction is accessible without testing.

## 11. Reading and progression

**Next:** [UX-T01](UX-T01.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Research and tool guidance:** https://www.nngroup.com/articles/ux-research-cheat-sheet/

**Author QA:** Screenshots, user interviews and actual browser accessibility checks have not been manufactured. Execute a real pilot before claiming usability improvements.

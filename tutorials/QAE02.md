# QAE02: Manual Functional, Accessibility and Exploratory Software Testing

**Module ID:** QAE02  
**Track:** Software Quality Assurance and Testing · Level 4  
**Prerequisites:** [QAE01](QAE01.md), [UX04](UX04.md)  
**Outcome:** Produce a reproducible test or transparent QA plan against a small authorized application.  
**Time:** 3–5 hours  
**Status:** Authored Markdown; live suite/classroom execution not yet independently validated.  
**Safety:** Synthetic examples and authorized local test resources only. Do not send live payments or expose private users.

## 1. Why this skill matters

Software can look finished while silently losing data. Testing makes behavior observable and separates a developer's intention from a result a learner can independently reproduce.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[Understand user task]-->B[Prepare test environment]
 B-->C[Execute exact cases]
 C-->D[Explore nearby states]
 D-->E[Keyboard and mobile review]
 E-->F[Log evidence and gaps]
~~~

**Text alternative:** Begin with a clear user task and expected behavior; create safe inputs; run bounded checks; report true observations; reproduce and correct defects; make a release decision grounded in evidence.

## 3. Beginner definitions

Functional testing checks behavior; accessibility testing checks equitable use; exploratory testing investigates while learning; test charter limits exploration scope; regression check detects return of old defects; cross-device checks compare relevant environments.

## 4. Guided practical from zero

1. Use a **local controlled** checklist prototype or labelled paper screens. Do not test live client systems or create real orders without authorization.
2. Write an exact smoke test: launch, check task A, go Back/forward, reload, confirm one selected, reset after confirmation. Keep PASS/FAIL/NOT RUN separate.
3. Choose exploration charter: In 15 minutes explore how invalid storage state and repeated quick taps affect progress. Start/stop and observations go into notes; exploratory does not mean aimless clicking.
4. Prepare boundary cases: all checked, none checked, rapidly repeated tapping, no items, extremely long task description and unavailable storage.
5. Run keyboard path when actual HTML is available: Tab focus, Space activates checkbox, focus visibly remains on selected control. Write expected sequence; do not infer keyboard support from a paper prototype.
6. Inspect labels, headings, status feedback, errors and 200% text resizing with actual browser. WCAG AA normal text contrast commonly 4.5:1 and large text 3:1 subject to conditions; measure before claiming compliance.
7. Test at phone width 320px and tablet width 768px, including landscape. No buttons should disappear, and critical text must reflow.
8. Introduce controlled network failure only on your authorized test setup; offline state must explain what remains saved rather than falsely saying fully synchronized.
9. Check screen-reader name/role/value with actual assistive technology when available. An automated audit cannot cover all user barriers.
10. Write summary containing exact environment/browser/device, steps, observed/expected, defects, severity and unexecuted accessibility checks. Do not claim full WCAG certification.

## 5. Guided repeat

A prototype visually shows labels but Tab cannot reach a button. Which test area failed, and what should a semantic implementation use?

## 6. Independent exercise

Run or plan a 15-case functional/accessibility/exploratory battery for fictional campus workshop registration, including two viewport sizes, three error paths and an ethical participant plan.

**Submit:** Case IDs, clear expected/observed values, source/test files if actually produced, environment, status PASS/FAIL/NOT RUN and an accessible defect description.

## 7. Worked answer

Visual appearance is insufficient to establish keyboard focus, zoom behavior or screen-reader operation. Every PASS requires actual observed execution.

## 8. Troubleshooting

Test script lacks input → add; browser emulator claimed physical-device test → qualify; colour-only state → text; untrusted production account test → stop.

## 9. Five questions and model answers

Functional test means? Behavior. Exploratory charter? Bounded investigation. Automated audit covers everything? No. Does a mock prove focus? No. Why record environment? Reproducibility.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Define test concept and scope | 5 |
| Guided work or labelled simulation | 5 |
| Independent different-data case | 5 |
| Precise expected/observed results | 5 |
| Fault reporting and safe recovery | 5 |
| Evidence, ethics and accessibility | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. A proposed test suite earns design marks, not executed-testing marks.

## 11. Offline and accessibility alternative

Use an invented state table and hand-check assertions. Draw focus order and state messages on paper. Record physical device, screen-reader or automated CI operations as NOT RUN when tools are not available.

## 12. Continue learning

**Next:** [QAE03](QAE03.md)  
**Tutorial Graph:** [Curriculum](../tutorial%20graph.md)  
**Documentation:** https://www.w3.org/WAI/test-evaluate/

**Quality boundary:** Tutorial authorship is not proof that the test was executed or that any live product is defect-free.

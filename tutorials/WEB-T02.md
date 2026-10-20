# WEB-T02: Browser Developer Tools: Inspect, Test and Debug

**Module ID:** WEB-T02  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [I05](I05.md), [QAE01](QAE01.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Use Browser DevTools safely to produce, explain, troubleshoot and verify a tangible learning artifact.  
**Tool/version:** Follow the linked official documentation for the installed version; no local tool session was run by the author in this commit.  
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

A web notice looks wrong on a small screen. Rather than guessing, developer tools allow inspection of a page's structure, live styles, JavaScript console and resource requests.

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
 A["Safe starting information"] --> B["Prepare Browser DevTools"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| DOM | Browser representation of HTML elements |
| Inspector | Tool for selecting page elements |
| Console | Messages and interactive JavaScript evaluation |
| Styles | CSS rules for a selected element |
| Responsive mode | Simulation of different viewport widths |
| Network panel | List of resources requested by the browser |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web-t02-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~html
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sample</title>
<style>body{font:1rem/1.5 system-ui;margin:0}main{max-width:38rem;margin:auto;padding:1rem}</style></head>
<body><main><h1>Practice notice</h1><p>Bring a notebook.</p></main></body></html>
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Create browser-lab/index.html containing the complete HTML sample. Open the saved file in Chrome, Edge or Firefox desktop. Never inspect systems outside your permitted scope.
2. Right-click Practice notice and choose Inspect, or use the browser's DevTools menu. Find the h1 element and its containing main.
3. Temporarily edit the h1 text in Inspector to Revised heading. Reload. Explain why it returns to Practice notice: DevTools did not save index.html.
4. Use the Styles panel to alter main background color. Reload, note the style reverts, then edit the actual local source if permanent styling is needed.
5. Open responsive/device toolbar, try 320px and 768px, and record text readability, navigation visibility and horizontal overflow. A simulated viewport is not a real mobile-device test.
6. Open Console. Type 2 + 3 by hand and observe 5. Then type a deliberately undefined name, missingPracticeVariable; expect a ReferenceError.
7. Open Network and reload. If index.html uses file://, do not invent HTTP 200 status; a local file is not an HTTP response.
8. Edit the source paragraph to Bring two notebooks, save and refresh. Confirm the change persists. If changes do not appear, verify the active file path.
9. Document five observed checks and one intentional error; never claim screenshots or responsive outcomes unless actually tested.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Temporarily edit paragraph text in Inspector, refresh, then edit source and refresh. Record which edit survived and why.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Make a fictional library hours HTML page. Provide the file, a DOM inspection note, two widths, temporary style change, console calculation, intentional error, permanent edit and observations in a test table.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

Inspector edits are temporary unless saved through an explicit supported workflow. 2+3 evaluates to 5. A missing variable causes ReferenceError. file:// documents do not prove HTTP success status.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Inspect unavailable | Restricted/mobile browser | Use a permitted desktop browser or instructor demonstration. |
| Console pasting blocked | Browser anti-self-XSS warning | Type only harmless arithmetic directly; never bypass browser protections. |
| No HTTP status | Opened file:// URL | Use a local HTTP server later if HTTP checking is required. |
| Changes disappear | Only inspector edited | Change the saved source file. |

**Prerequisite recovery:** Revisit [I05](I05.md), [QAE01](QAE01.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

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

1. **What is DOM?** Browser structure representing page content.
2. **Do Inspector edits persist?** Not by default.
3. **What does console display?** Messages, errors and evaluated expressions.
4. **Is emulation real phone testing?** No.
5. **Why use Network panel?** To inspect resource requests.

## 15. Printable, low-data and accessibility adaptation

Draw main → h1 and p; identify what can be read in Elements, Styles, Console and Network.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [I05](I05.md), [QAE01](QAE01.md).  
**Next in reverse-authoring queue:** WEB-T01 (verify the relevant lesson exists before linking).  
**Official reading:** https://developer.chrome.com/docs/devtools/overview  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

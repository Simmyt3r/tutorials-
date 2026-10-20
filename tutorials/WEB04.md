# WEB04: Forms and Browser Validation with JavaScript

**Module ID:** WEB04  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB03](WEB03.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Use HTML and JavaScript safely to produce, explain, troubleshoot and verify a tangible learning artifact.  
**Tool/version:** Follow the linked official documentation for the installed version; no local tool session was run by the author in this commit.  
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

An event seat checker must reject empty titles and invalid quantities. Form labels, native constraints and JavaScript checks help users avoid mistakes, but cannot replace server-side security.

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
 A["Safe starting information"] --> B["Prepare HTML and JavaScript"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Form | Grouped inputs submitted together |
| Label | Accessible name attached to an input |
| Constraint | Allowed value rule |
| Submit event | Action when submitting form |
| preventDefault | Stops default form navigation |
| textContent | Sets text rather than markup |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web04-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~html
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Seats</title></head>
<body><main><h1>Seat checker (demo)</h1><p>No registration is sent or stored.</p>
<form id="check"><label for="name">Event</label><input name="name" id="name" maxlength="40" required>
<label for="seats">Seats (1–4)</label><input name="seats" id="seats" type="number" min="1" max="4" step="1" required>
<button>Check</button></form><p id="feedback" role="status" aria-live="polite"></p>
</main><script>
const form=document.querySelector('#check');
form.addEventListener('submit',function(event){
 event.preventDefault();
 const name=form.elements.name.value.trim();
 const seats=Number(form.elements.seats.value);
 const ok=name.length>0&&name.length<=40&&Number.isInteger(seats)&&seats>=1&&seats<=4;
 document.querySelector('#feedback').textContent=ok?'Demo: '+name+', '+seats+' seats. Nothing sent.':'Enter event and 1–4 whole-number seats.';
});
</script></body></html>
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Create form-lab/index.html with the complete example and save it as real HTML.
2. Identify form, the two label-for/input-id pairs, button and role=status feedback region.
3. Open the page. Enter Coding Basics and 2, submit and check for local-only confirmation.
4. Test blank name, seat count 0, 5 and 2.5. Browser constraints can block submission before script executes; record which layer rejected.
5. Navigate using Tab and Enter. Confirm focus order follows document order.
6. Try a fictional title containing <b>Class</b>. The output uses textContent and must show it as text rather than HTML.
7. Temporarily break the form selector, view any Console error in your own browser, then restore.
8. Write six expected/observed tests with status PASS, FAIL or NOT RUN.
9. Explain that malicious clients can bypass native/browser checks, so a real backend needs its own rules and data-safety controls.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Change allowed seats from 1–4 to 1–6 in HTML and JS, then test 6 (allowed) and 7 (rejected). Explain the inconsistent outcome if only one layer is changed.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Build a fictional printing request checker with a job title and copies 1–20, proper labels, demo-only feedback, keyboard navigation and six tests. Do not collect real customer information.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

The script's range requires integer 1–4. Browser native validation may prevent handler execution for invalid inputs. textContent displays input as text; no data is transmitted.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Submit appears inactive | Native validation blocked invalid fields | Check field validity then console. |
| Cannot access field | Mismatch name/id | Align markup and JS. |
| Injected markup displayed as HTML | Used innerHTML with untrusted input | Use textContent. |
| Learner thinks request was sent | Ambiguous message | Keep demo-only disclosure. |

**Prerequisite recovery:** Revisit [WEB03](WEB03.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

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

1. **Purpose of label?** Names input accessibly.
2. **What does required check?** Whether field is provided.
3. **What does preventDefault do?** Stops normal submit navigation.
4. **Is client validation sufficient?** No.
5. **Why Number.isInteger?** To exclude fractional counts.

## 15. Printable, low-data and accessibility adaptation

Mark 0, 1, 4, 5 and 2.5 as valid/invalid. Describe expected native-browser versus JS feedback.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [WEB03](WEB03.md).  
**Next in reverse-authoring queue:** WEB03 (verify the relevant lesson exists before linking).  
**Official reading:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

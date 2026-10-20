# WEB03: JavaScript Basics: Variables, Events and a Counter

**Module ID:** WEB03  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB02](WEB02.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Use Browser JavaScript safely to produce, explain, troubleshoot and verify a tangible learning artifact.  
**Tool/version:** Follow the linked official documentation for the installed version; no local tool session was run by the author in this commit.  
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

HTML explains content, CSS makes it readable, and JavaScript responds to actions. A three-task counter makes variables, conditions, functions and browser events visible.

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
 A["Safe starting information"] --> B["Prepare Browser JavaScript"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Variable | A named value |
| Function | Reusable instruction group |
| Event | Action triggering code |
| Condition | Rule choosing a path |
| DOM | Browser representation of page elements |
| Debug | Locate and correct an error |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web03-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~html
<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Counter</title></head><body>
<main><h1>Three practice tasks</h1><button id="complete" type="button">Complete one</button>
<p id="progress" role="status">0 of 3 finished</p></main>
<script>
let completed=0;
const total=3;
const output=document.querySelector('#progress');
function update(){output.textContent=completed+' of '+total+' finished';}
document.querySelector('#complete').addEventListener('click',function(){
 if(completed<total){completed=completed+1;}
 update();
});
</script></body></html>
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Create js-lab/index.html with the full sample. Identify heading, button and status paragraph before reading script.
2. Open the file in a browser. Record initial 0 of 3 finished.
3. Explain let completed = 0 as changeable state and const total = 3 as a value not reassigned here.
4. Press Complete one once, twice and three times; expect 1, 2 and 3 of 3.
5. Click a fourth time. The conditional completed < total keeps the result at 3.
6. Change total to 5, save and refresh. Predict and test five increments, then restore the original code.
7. Locate function update() and explain why textContent updates readable text, not HTML markup.
8. Deliberately change the selector #complete to #missing and inspect the console error; repair it.
9. Use Tab and Space/Enter for button operation. Refresh the page and note the counter resets because no persistent storage exists.
10. Document six checks including the fourth click, keyboard and refresh limitations.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Add a Reset button that sets completed=0 and calls update(); test click, click, reset, click.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Create a 4-item fictional library-stock progress counter with Increase and Reset actions. Ensure it does not exceed four and describe why refreshing resets it.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

Expected states: 0→1→2→3→3 after four clicks. With Reset state returns to 0. This sample does not use local storage or a database.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Button not responding | Wrong id/listener | Match selectors to elements. |
| Counter exceeds limit | Missing condition | Guard increment. |
| Text stays same | update not called | Call after changing state. |
| Progress disappears on reload | No storage | Record limitation. |

**Prerequisite recovery:** Revisit [WEB02](WEB02.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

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

1. **What is a variable?** A named value.
2. **What is an event?** An action listened for.
3. **Why textContent?** Sets text safely.
4. **What prevents 4 of 3?** The boundary condition.
5. **Does data survive reload?** No.

## 15. Printable, low-data and accessibility adaptation

Trace completed: 0,1,2,3,3. Then reset to 0; write all expected messages.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [WEB02](WEB02.md).  
**Next in reverse-authoring queue:** WEB02 (verify the relevant lesson exists before linking).  
**Official reading:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

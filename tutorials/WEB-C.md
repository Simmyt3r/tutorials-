# WEB-C: Web Capstone: Accessible Training-Enquiry Demo

**Module ID:** WEB-C  
**Track / level:** Web development · Final capstone  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB01](WEB01.md), [WEB02](WEB02.md), [WEB03](WEB03.md), [WEB04](WEB04.md), [WEB05](WEB05.md), [WEB06](WEB06.md)  
**Estimated learning time:** 10–14 hours (guided and independent tasks)  
**Practical goal:** Use HTML/CSS/JavaScript safely to produce, explain, troubleshoot and verify a tangible learning artifact.  
**Tool/version:** Follow the linked official documentation for the installed version; no local tool session was run by the author in this commit.  
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

A training centre needs a mobile-friendly page with a clear service description and a safe enquiry checker. This final project connects structure, styling, client validation, testing and responsible release. It is explicitly a demo, not a real data-collection service.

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
 A["Safe starting information"] --> B["Prepare HTML/CSS/JavaScript"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Capstone | Project combining many skills |
| Acceptance criterion | Observable condition for success |
| Responsive | Works at a variety of widths |
| Validation | Checking inputs against rules |
| Regression | Old function failing after a change |
| Release gate | Evidence required before publishing |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web-c-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

**index.html**
~~~html
<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Training Enquiry Demo</title><link rel="stylesheet" href="style.css"><script defer src="app.js"></script>
</head><body><main class="card"><h1>Community Training Demo</h1>
<p>Practice only. Nothing will be submitted or saved.</p>
<form id="enquiry"><label for="topic">Topic</label><input name="topic" id="topic" maxlength="40" required>
<label for="sessions">Sessions (1 to 5)</label><input id="sessions" name="sessions" type="number" min="1" max="5" step="1" required>
<button type="submit">Check enquiry</button></form><p id="feedback" role="status" aria-live="polite"></p>
</main></body></html>
~~~

**style.css**
~~~css
*{box-sizing:border-box}body{margin:0;background:#edf2f6;color:#182b3a;font:1rem/1.6 system-ui,sans-serif}
.card{max-width:38rem;margin:1.5rem auto;padding:1.5rem;background:white;border-radius:.75rem}
form{display:grid;gap:.65rem}input,button{font:inherit;padding:.65rem;min-width:0}
button{background:#123b68;color:white;border:0;cursor:pointer}
button:focus-visible,input:focus-visible{outline:3px solid #b45d00;outline-offset:3px}
@media(max-width:36rem){.card{margin:0;border-radius:0}}
~~~

**app.js**
~~~js
const form=document.querySelector('#enquiry');
const output=document.querySelector('#feedback');
form.addEventListener('submit',event=>{
  event.preventDefault();
  const topic=form.elements.topic.value.trim();
  const sessions=Number(form.elements.sessions.value);
  const valid=topic.length>0&&topic.length<=40&&Number.isInteger(sessions)&&sessions>=1&&sessions<=5;
  output.textContent=valid
    ? 'Demo only: '+topic+', '+sessions+' session(s). Nothing was sent.'
    : 'Enter a topic and 1–5 whole-number sessions.';
});
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Write three requirements: page works at narrow width, visitor can reach inputs via keyboard, and fictional enquiry accepts only a topic plus 1–5 whole-number sessions.
2. Create web-capstone folder with index.html, style.css and app.js using the complete sample above. Save each file without extra extensions.
3. Open index.html in the browser. Confirm headline, descriptive demo disclaimer, topic and session controls, button and feedback region.
4. Enter Intro to ICT and 2 sessions. Click Check enquiry. Expect a local-only message saying nothing was sent.
5. Test invalid sessions 0, 6, fractional 2.5 and an empty topic. Browser built-in validation may prevent submission before JavaScript runs; record which layer responded.
6. Use only a fictional HTML-looking title such as <b>Class</b> and confirm it is displayed as text using textContent, not interpreted as markup.
7. At a small viewport (~320px) and larger viewport (~768px), check text wrapping, form width and visible keyboard focus. Increase zoom.
8. Change the maximum permitted sessions to 4 in both HTML and JavaScript, retest 4 and 5, then restore the original rules.
9. Prepare README.md with requirements, file map, tests, observations, limitations, privacy note and exact steps to reproduce. Git is optional but desirable when available.
10. Do not claim to receive actual bookings: there is no backend, persistence, identity check, spam protection or server validation. Any external publication must be authorized and clearly marked demonstration-only.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Modify the checker to validate three fields by adding a fictional category dropdown (online/classroom) with only two accepted values. Explain how HTML and JS must agree.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Create a fictional library attendance checker with activity and number of visitors (1–3), responsive layout, accessible fields and eight manual tests; submit all three source files plus README and a PASS/FAIL/NOT RUN log.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

Expected valid example: Intro to ICT, 2 produces a demo-only confirmation. Empty activity or out-of-range number is rejected (sometimes by native HTML validation). The data is never transmitted, and any real service would require secure server logic.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Unstyled HTML | Missing or wrong CSS link | Check style.css filename and href. |
| Form click does nothing | Script or selector wrong | Check console, script path and ids. |
| Number accepted inconsistently | HTML and JS limits differ | Align both and add server checks in any production version. |
| Claims bookings were sent | Misleading interface | Retain clear local-only explanation. |

**Prerequisite recovery:** Revisit [WEB01](WEB01.md), [WEB02](WEB02.md), [WEB03](WEB03.md), [WEB04](WEB04.md), [WEB05](WEB05.md), [WEB06](WEB06.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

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

1. **Is this a real booking system?** No; nothing is sent or stored.
2. **Why use textContent?** To display user text safely as text.
3. **What does a responsive check test?** Layout behavior at different widths.
4. **Why test keyboard focus?** Some users navigate without a mouse.
5. **What is missing for production?** Backend validation, data/privacy rules and abuse controls.

## 15. Printable, low-data and accessibility adaptation

Draw three files feeding the browser, then a two-outcome validation diagram. Write eight expected tests, each clearly labelled NOT RUN unless executed.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [WEB01](WEB01.md), [WEB02](WEB02.md), [WEB03](WEB03.md), [WEB04](WEB04.md), [WEB05](WEB05.md), [WEB06](WEB06.md).  
**Next in reverse-authoring queue:** WEB06 (verify the relevant lesson exists before linking).  
**Official reading:** https://developer.mozilla.org/en-US/docs/Learn_web_development  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

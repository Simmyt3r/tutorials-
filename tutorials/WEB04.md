# WEB04: Forms and Browser Validation with JavaScript

**Module ID:** WEB04  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB03](WEB03.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Build a local-only labelled form checker with native constraints, JavaScript validation and a safe no-script state.
**Tool/version:** Record the installed environment and the specific checks actually performed; browser, assistive-technology and novice validation remain separate.
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

An event seat checker must reject empty titles and invalid quantities. Form labels, native constraints and JavaScript checks help users avoid mistakes, but cannot replace server-side security.

**Completed example:** After the guided exercise you should have a specific reproducible artifact, plus an evidence table showing what actually happened. Do not mistake expected output for an observed result.

## 2. Learning outcomes

After this lesson the learner should be able to:
1. Associate labels and controls and explain native validity rules.
2. Keep the demonstration disabled until its JavaScript handler is installed.
3. Trim text and validate a whole-number count in a separate function.
4. Distinguish native rejection, script rejection and local success.
5. Explain why client validation cannot secure a real backend.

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
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Seat checker</title></head>
<body><main>
<h1>Seat checker (demo)</h1>
<p>No registration is sent or stored. Use fictional text.</p>
<noscript><p>JavaScript is unavailable. This practice checker stays disabled.</p></noscript>
<form id="check">
  <fieldset id="controls" disabled>
    <legend>Practice event details</legend>
    <label for="event-title">Event</label>
    <input name="eventTitle" id="event-title" maxlength="40" required>
    <label for="seats">Seats (1–4)</label>
    <input name="seats" id="seats" type="number" min="1" max="4" step="1" required>
    <button type="submit">Check locally</button>
  </fieldset>
</form>
<p id="feedback" role="status" aria-live="polite">Checker unavailable until the practice script loads.</p>
</main><script>
const form = document.querySelector('#check');
const output = document.querySelector('#feedback');
function validateRequest(title, rawSeats) {
  const name = title.trim();
  const seats = Number(rawSeats);
  const ok = name.length > 0 && name.length <= 40 &&
    Number.isInteger(seats) && seats >= 1 && seats <= 4;
  return {ok, name, seats};
}
form.addEventListener('submit', event => {
  event.preventDefault();
  const result = validateRequest(
    form.elements.namedItem('eventTitle').value,
    form.elements.namedItem('seats').value
  );
  output.textContent = result.ok
    ? 'Demo: ' + result.name + ', ' + result.seats + ' seats. Nothing sent.'
    : 'Enter event and 1–4 whole-number seats.';
});
document.querySelector('#controls').disabled = false;
output.textContent = 'Ready for a local-only check. Nothing will be sent.';
</script></body></html>
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Create form-lab/index.html with the complete example and save it as real HTML.
2. Identify form, fieldset, legend, both label-for/input-id pairs, button and role=status feedback region. Explain why the fieldset starts disabled and where the script enables it.
3. Open the page. Enter Coding Basics and 2, submit and check for local-only confirmation.
4. Test blank name, seat count 0, 5 and 2.5. Browser constraints can block submission before script executes; record which layer rejected.
5. Navigate using Tab and Enter. Confirm focus order follows document order.
6. Try a fictional title containing <b>Class</b>. The output uses textContent and must show it as text rather than HTML.
7. Temporarily break the form selector, view any Console error in your own browser, then restore.
8. Write six expected/observed tests with status PASS, FAIL or NOT RUN. Add a no-script/missing-script check: the practice fields stay disabled. Record native validity feedback separately from script-generated feedback.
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

The script's range requires integer 1–4. Browser native validation may prevent handler execution for invalid inputs. textContent displays input as text.

### Trace both validation layers

| Input | Native layer | Script layer if reached |
| --- | --- | --- |
| Coding Basics, 2 | Pass | Valid local message |
| Empty title, 2 | Required field blocks submit | Would be invalid |
| Spaces-only title, 2 | Non-empty HTML text may pass | trim() makes it empty; reject |
| Coding Basics, 0 or 5 | Range constraint blocks | Range check rejects |
| Coding Basics, 2.5 | Step constraint blocks | Integer check rejects |
| <b>Class</b>, 1 | Pass | Literal text, not an inserted bold element |

**Why initially disabled?** The fieldset is enabled only after the handler is registered. With JavaScript unavailable, the controls stay disabled and the noscript message explains why. If the script fails before initialization finishes, do not enable controls manually merely to complete the lesson. This avoids normal form-navigation fallback in the intended demo; it is not a server-security mechanism.

**Named lookup:** form.elements.namedItem('eventTitle') explicitly finds a control by its name/id. Keep these names aligned when adapting the example.

### Independent printing checker recipe

In a separate copy, rename Event to Job title and Seats to Copies. Update the label/input pairs, names, legend, feedback and rules. Copies must be whole numbers **1–20** in both HTML and JavaScript. Tests must include 0, 1, 20, 21, 1.5, spaces-only title and a valid fictional job. The boundary answer is 1 and 20 accepted, the others rejected as appropriate. The interface must continue to say that nothing is sent or stored.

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
**Next learning step:** [WEB05: Backends and HTTP](WEB05.md)
**Official reading:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Targeted verification, 28 October 2026:** Selected scripts were executed with Node.js v24.22.1 in a minimal DOM harness: eight rule cases, prevention of default submission and literal-text feedback passed. Native validation UI, actual no-script behavior and assistive-technology handling remain untested.

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

# WEB02: CSS: Create a Responsive and Accessible Layout

**Module ID:** WEB02  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [WEB01](WEB01.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Style a three-card library page with readable spacing, responsive wrapping and visible keyboard focus.
**Tool/version:** Record the installed environment and the specific checks actually performed; browser, assistive-technology and novice validation remain separate.
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

A page might contain correct information but be hard to use on a phone. CSS improves spacing, readable contrast, layout and visible keyboard focus while preserving the HTML structure.

**Completed example:** After the guided exercise you should have a specific reproducible artifact, plus an evidence table showing what actually happened. Do not mistake expected output for an observed result.

## 2. Learning outcomes

After this lesson the learner should be able to:
1. Explain a selector, declaration and the box model using this page.
2. Link an external stylesheet and diagnose a wrong path.
3. Make three related cards wrap without fixed-width overflow.
4. Test narrow width, zoom and keyboard-visible focus separately.
5. Retain meaningful HTML when the stylesheet is unavailable.

## 3. Visual workflow

~~~mermaid
flowchart LR
 A["Safe starting information"] --> B["Prepare CSS"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| Selector | Chooses an element |
| Property | Visual setting |
| Value | Setting's chosen amount |
| Padding | Space inside an element |
| Margin | Space outside an element |
| Responsive | Adapts to available width |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web02-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

**index.html**
~~~html
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Services</title><link rel="stylesheet" href="style.css"></head>
<body><main class="wrap"><h1>Community Learning</h1><div class="cards">
<section class="card"><h2>Computer Basics</h2><p>Learn file handling.</p></section>
<section class="card"><h2>Web Basics</h2><p>Learn HTML and CSS.</p></section>
</div><p><a href="mailto:hello@example.invalid">Example contact</a></p></main></body></html>
~~~

**style.css**
~~~css
*{box-sizing:border-box}
body{margin:0;background:#f1f5f8;color:#152d40;font:1rem/1.6 system-ui,sans-serif}
.wrap{max-width:52rem;margin:auto;padding:1.25rem}
.cards{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr))}
.card{background:white;border:1px solid #c7d2d9;padding:1rem;border-radius:.6rem}
a{color:#064a82}
a:focus-visible{outline:3px solid #a64500;outline-offset:3px}
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Create css-lab folder with the HTML and CSS files as shown. Ensure the link href exactly matches style.css.
2. Open index.html and locate the main title and two service cards.
3. Identify body selector, .wrap class selector and .card class selector; explain what each affects.
4. Compare padding inside cards and margin outside. Increase .card padding and observe the difference.
5. Resize the browser near 320px, then 768px. Check for horizontal scrolling and readable content; a simulated viewport is not a substitute for testing actual devices.
6. Use keyboard Tab to focus the example contact link. Explain what the :focus-visible outline does.
7. Increase browser zoom, inspect wrapping and adjust spacing if clipped.
8. Add a third card. Observe how responsive grid reorganizes as space changes.
9. Temporarily remove stylesheet link; confirm heading structure and words still make sense without CSS.
10. Write six expected/observed checks including narrow view, focus, zoom and stylesheet presence.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Change the background to a light blue-gray and add a third service. Test whether contrast and layout remain usable.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Create a fictional library services layout using three cards, semantic headings, keyboard-visible focus and a 320px-friendly layout. Submit HTML, CSS and six observational tests.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

External CSS styles the page while semantic HTML remains meaningful. Cards should wrap based on available width; fixed widths that cause overflow should be avoided. Keyboard focus must remain visually identifiable.

### Explain the supplied CSS before changing it

| Rule | What it contributes | Small experiment |
| --- | --- | --- |
| box-sizing:border-box | Width includes padding/border | Inspect a card's box dimensions |
| .wrap max-width | Limits line length on a wide window | Compare narrow and wide views |
| .card padding | Space between card edge and contents | Change 1rem to 1.5rem in a copy |
| display:grid and gap | Layout and spacing between cards | Compare gap with card padding |
| auto-fit/minmax | Creates as many usable tracks as fit | Add a third card and resize |
| :focus-visible | Visible keyboard focus | Tab to a link without removing its outline |

### Independent library markup

Keep the supplied style.css, but replace the body content in a fresh HTML file with this semantic structure:

~~~html
<main class="wrap">
  <h1>Practice Library Services</h1>
  <div class="cards">
    <section class="card"><h2>Borrow</h2><p>Read the fictional borrowing guide.</p></section>
    <section class="card"><h2>Study</h2><p>Find a quiet practice space.</p></section>
    <section class="card"><h2>Ask</h2><p>Use the classroom help channel.</p></section>
  </div>
  <p><a href="#help">Read the practice help note</a></p>
  <section id="help"><h2>Help note</h2><p>This page is a fictional layout exercise.</p></section>
</main>
~~~

Retain the document head, language and viewport from the guided example. The fragment is not a complete document by itself.

**Six checks:** stylesheet applied; all three card titles/content present; no horizontal overflow at a 320px test viewport; usable wrapping at a larger width; link receives visible keyboard focus and reaches Help note; text/heading order remains understandable with the stylesheet temporarily disconnected. Test zoom separately. Exact column count depends on available width and font settings, so report the measured layout rather than assume a particular device model.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| No visual change | Stylesheet path wrong | Check href and filename. |
| Horizontal overflow | Fixed large width | Use max-width and responsive CSS. |
| Keyboard focus invisible | Outline removed | Restore visible :focus-visible style. |
| Unreadable text | Weak contrast or tiny font | Use readable size and stronger contrast. |

**Prerequisite recovery:** Revisit [WEB01](WEB01.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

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

1. **What is CSS for?** Appearance/layout.
2. **What does padding add?** Inside spacing.
3. **What does margin add?** Outside spacing.
4. **What is responsive design?** Adapts to available space.
5. **Why show focus?** Keyboard accessibility.

## 15. Printable, low-data and accessibility adaptation

Sketch two cards on desktop and stacked cards on phone. Label padding, margin and keyboard focus outline.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [WEB01](WEB01.md).  
**Next learning step:** [WEB03: JavaScript basics](WEB03.md)
**Official reading:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

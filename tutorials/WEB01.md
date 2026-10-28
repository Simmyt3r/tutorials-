# WEB01: HTML: Build Your First Meaningful Web Page

**Module ID:** WEB01  
**Track / level:** Web development · Beginner-to-intermediate structured lesson  
**Audience:** First-time learners after the stated prerequisites; instructor support or a paper alternative where devices are limited.  
**Prerequisites:** [E01](E01.md), [F07](F07.md)  
**Estimated learning time:** 4–6 hours (guided and independent tasks)  
**Practical goal:** Create and reopen a semantic HTML notice; distinguish metadata from visible content and independently build a society page.
**Tool/version:** Record the installed environment and the specific checks actually performed; browser, assistive-technology and novice validation remain separate.
**Cost and access:** Free teaching materials; software requirements, data usage and device availability must be checked locally. Real exercises require a permitted device; the paper option develops concepts but is not proof of tool mastery.  
**Editorial status:** Authored Markdown, untested with actual novices and unverified on individual software installations.

## 1. Everyday problem and why this matters

An online notice should explain what something is, where it happens and whom to contact. HTML describes meaningful structure; it does not require paid tools or any framework.

**Completed example:** After the guided exercise you should have a specific reproducible artifact, plus an evidence table showing what actually happened. Do not mistake expected output for an observed result.

## 2. Learning outcomes

After this lesson the learner should be able to:
1. Place title/charset/language metadata in the correct HTML locations.
2. Use h1/h2, sections, paragraphs, lists and meaningful link text.
3. Save a real .html file, reopen it and verify a changed visible detail.
4. Build the independent society page and check its required structure.
5. Explain what the fictional contact link does and retain source/test notes.

## 3. Visual workflow

~~~mermaid
flowchart LR
 A["Safe starting information"] --> B["Prepare Plain text editor and browser"]
 B --> C["Perform guided example"]
 C --> D["Check expected versus observed"]
 D --> E["Attempt changed-data task"]
 E --> F["Explain errors and retain evidence"]
~~~

**Text alternative:** Start with synthetic or authorized information; prepare the tool; perform an example; compare its predictions with observed outputs; try a different task; then document errors and learning evidence. A paper-only attempt is not marked as software executed.

## 4. Vocabulary in simple English

| Term | Meaning |
| --- | --- |
| HTML | Language for structured web content |
| Element | A tag and its content |
| Head | Non-visible document metadata |
| Body | Visible page content |
| Heading | Semantic title for a section |
| Link | Connection to another resource |

**Check before proceeding:** Explain the first two terms to someone who has never used this tool. If they cannot distinguish them, reread the analogy above.

## 5. Safe preparation and access

- Use **only synthetic data**. Do not use NINs, real student records, banking details, passwords, private photos or secrets.
- Use software on your own device or an explicitly authorized classroom device. Do not test unfamiliar websites or accounts without permission.
- Keep source, notes and evidence in a separate folder named `web01-practice`. Add a readable `README.md` and `test-log.md`.
- If the device, install permissions or data allowance are unavailable, use the printed alternative in section 15 and honestly record physical steps as **NOT RUN**.

## 6. Guided worked example and exact expected output

~~~html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ICT Workshop Notice</title>
</head>
<body>
<header><p>Community Learning Centre</p></header>
<main>
<h1>ICT Workshop</h1>
<p>Everyone can start with the basics.</p>
<section aria-labelledby="details"><h2 id="details">Details</h2><p>Venue: Reading Room A.</p><p>Time: 10:00 AM.</p></section>
<p><a href="mailto:hello@example.invalid">Contact example (not active)</a></p>
</main>
<footer><p>Fictional teaching example.</p></footer>
</body></html>
~~~

**Instructor checkpoint:** Identify input, the steps that transform it and how a different reader would recognize correct output. All sample names, addresses and circumstances are invented.

## 7. Step-by-step guided practical

1. Create my-first-website folder and save a plain-text file named index.html; verify it is not index.html.txt.
2. Copy the sample from doctype to closing html tag. Explain how matching opening and closing tags group content.
3. Identify html lang=en as language information for tools and accessibility.
4. Identify head, charset, viewport and title. Locate the title text in the browser tab.
5. Identify body, header, main, h1, section, h2, p and footer. Explain the purpose of each, not merely the font size.
6. Open the saved file with a browser. Observe a main heading and workshop details.
7. Change Venue: Reading Room A to Room B. Save, refresh and confirm changed visible text.
8. Add a section headed What to bring, plus a paragraph Notebook and pen. Keep the heading order logical.
9. Explain why example.invalid cannot send email to a real organizer; it is intentional fictional contact information.
10. Write a test log for filename, title, h1, section headings, save/refresh and understandable link text.

**Observation log template:**

| Check | Expected | Observed (only after actual run) | Status |
| --- | --- | --- | --- |
| Basic example | Outcome stated above | Record the actual result | PASS / FAIL / NOT RUN |
| Boundary or error case | Rejected, handled or explained | Record the actual result | PASS / FAIL / NOT RUN |
| Save/reload/cleanup | No accidental data loss or exposure | Record the actual result | PASS / FAIL / NOT RUN |

## 8. Guided variation: apply the idea to changed information

Replace workshop with a fictional photography class, retaining semantic structure and adjusting time, venue and description.

**Before trying:** Write a prediction. **After trying:** compare the prediction with observed behavior and state why they agree or disagree. Do not fill observations in advance.

## 9. Independent assignment

Create a fictional student society page with doctype, lang, title, h1, two h2 sections, three-item agenda list and a fictional contact link. Provide source, expected appearance and actual observation if run.

**Submit:** Source text or a correctly labelled paper trace, an explanation in your own words, an accurate diagram, at least five test cases with expected/observed distinction, and one reflection about usability, privacy or accessibility.

## 10. Worked answer and checking guide

### Complete model answer: a fictional student society

Try section 9 before reading this answer. Save the following as `index.html` in a separate model-answer folder so it does not overwrite your attempt.

~~~html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Student Makers Society</title>
</head>
<body>
  <main>
    <h1>Student Makers Society</h1>
    <p>A fictional group for learning by building small projects.</p>
    <section aria-labelledby="about">
      <h2 id="about">About our meeting</h2>
      <p>Meet in Practice Room B at 2:00 PM.</p>
    </section>
    <section aria-labelledby="agenda">
      <h2 id="agenda">Agenda</h2>
      <ol>
        <li>Introduce one project idea.</li>
        <li>Build a paper prototype.</li>
        <li>Share feedback and choose a next step.</li>
      </ol>
    </section>
    <p><a href="mailto:makers@example.invalid">Fictional society email (not active)</a></p>
  </main>
</body>
</html>
~~~

**Why it satisfies the task:** the head contains the tab title and metadata; main contains visible content; one h1 identifies the page; two h2 headings identify sections; ol/li creates a real three-item agenda. Styling comes in WEB02.

### Five checks with exact expectations

| Action | Expected result | What a mismatch suggests |
| --- | --- | --- |
| Open index.html | Page displays content rather than raw source | Wrong extension or viewer |
| Read browser tab | Student Makers Society | Missing/incorrect title, wrong file or unsaved edit |
| Read page headings | One main title, then About our meeting and Agenda | Missing or incorrect heading elements |
| Read agenda | Three numbered items in the supplied order | Text entered without ol/li or missing item |
| Change Room B to Room C, save and refresh | Visible venue becomes Practice Room C | Wrong file open, edit unsaved or page not refreshed |

These expectations have not been recorded as browser observations by this authoring change. Fill in your own actual observations. The fictional email is deliberately not a working delivery test.

**Changed-data self-check:** set the time to 3:30 PM and add a fourth agenda item, “Record the next meeting task.” The page should show the changed time and four numbered items; the tab title should remain unchanged.

**Useful failure experiment:** in a copy, change the title text only. Predict which visible text changes after refresh. Only the browser tab title changes; h1 remains Student Makers Society. This distinguishes document metadata from body content without needing a server.

**Acceptance checks:** The answer must match the stated constraints, include reproducible evidence where tool operation is claimed, identify any missing functionality and never label simulated evidence as production performance.

## 11. Common mistakes and practical recovery

| Problem | Likely reason | Recovery action |
| --- | --- | --- |
| Raw tags show | File extension wrong | Save as real .html and use browser. |
| Missing tab title | No title in head | Add descriptive title. |
| Link appears nonfunctional | example.invalid intentional | Label as fictional and don't claim working email. |
| Heading hierarchy weak | Skipping logical levels | Use one main heading and section headings. |

**Prerequisite recovery:** Revisit [E01](E01.md), [F07](F07.md). If platform access prevents practice, switch to supported offline instruction and do not bypass security controls.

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

1. **What is HTML for?** Page structure.
2. **Where does tab title live?** Head/title.
3. **What is main for?** Primary unique content.
4. **Is h1 merely a large font?** No, it is semantic.
5. **Why use .html?** Browser recognizes HTML document.

## 15. Printable, low-data and accessibility adaptation

Draw html splitting into head and body; draw body containing main, h1, section/h2/p. Label metadata versus visible content.

A learner may explain diagrams through typed, spoken, signed or accessible means. Grades should reflect demonstrated knowledge, not accent, equipment ownership or personal circumstances.

## 16. Recap, next step and editorial verification

You have learned the vocabulary, worked through a complete example, handled a changed-data case and identified the boundary between demonstration and real execution.

**Published prerequisites:** [E01](E01.md), [F07](F07.md).  
**Next learning lesson:** [WEB02](WEB02.md) — continue the web-development sequence after completing this lesson's independent task.  
**Official reading:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [Production checklist](../TODO.md).

**Author verification status:**
- [x] Full sample, instructions, independent changed-data task, answer key, safe recovery, rubric and diagram are present.
- [x] Text alternative accompanies diagram; fictional/synthetic samples used.
- [ ] Tool execution on actual target versions.
- [ ] Independent classroom and accessibility review with beginners.
- [ ] Formal reviewer sign-off.

**Publication honesty:** Content authored and committed; demonstrated classroom proficiency and app execution are not asserted.

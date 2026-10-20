# RES05: Write a Research Report, Figures, Citations and Presentation

**Module ID:** RES05  
**Track / level:** Research Methods and Academic Computing · Level 4  
**Prerequisites:** [RES04](RES04.md), [RES02](RES02.md), [I06](I06.md)  
**Practical outcome:** Produce a transparent mini-report with correctly labelled synthetic figures and traceable citations.  
**Estimated time:** 5–7 hours  
**Primary tool:** LibreOffice Writer/Impress or Markdown  
**Cost / account / platform:** Free desktop editor and printable alternative  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Good reporting lets another person tell what was planned, what actually happened, what the numbers mean and what remains unknown. A decorative chart without provenance is not a research result.

**See the end product first:** Produce a transparent mini-report with correctly labelled synthetic figures and traceable citations. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [RES04](RES04.md), [RES02](RES02.md), [I06](I06.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Select claim and scope"]
  B["Write methods before interpretation"]
  C["Prepare tables and captions"]
  D["Distinguish results from discussion"]
  E["Validate citations and originality"]
  F["Export and present"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Select claim and scope; 2. Write methods before interpretation; 3. Prepare tables and captions; 4. Distinguish results from discussion; 5. Validate citations and originality; 6. Export and present. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Abstract | Short summary of question/method/result/limit | 150-word overview |
| Method | Replicable steps and eligibility rules | Synthetic data generation |
| Result | What calculation showed | Mean 60 seconds |
| Discussion | Meaning, alternatives and limits | Sampling bias |
| Attribution | Credit for source material | Verifiable author/date |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: LibreOffice Writer/Impress or Markdown. Free desktop editor and printable alternative. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Produce a transparent mini-report with correctly labelled synthetic figures and traceable citations.

1. Create folder research-practice with report.md, data.csv, figure-description.txt and references.md. Use fake figures from RES04.

2. Write a title explicitly saying 'Synthetic demonstration: file-finding time', author line with 'classroom example', and an abstract stating no real participants were studied.

3. Introduce background with a scoped question; any external claims require sources actually read and correctly cited.

4. Describe method: five invented time values, seconds as unit, how median/mean/range were calculated, missing rule and whether any records were excluded.

5. Make Table 1 with 30,40,50,60,120; a footer defines n=5 and units. Include text alternative for a chart so a reader can access values without colour or an image.

6. Write results separately: mean 60 seconds, median 50 seconds, range 90 seconds. Do not call this evidence of benefit.

7. Write discussion: one long value raised the mean; no controls, random sampling or actual observation. Name other explanations and missing evidence.

8. Check citations: every reference must map to a genuinely consulted source. Prefer paraphrase plus attribution; avoid unattributed near-copying and imaginary URLs or DOIs.

9. Prepare four accessible slides: question, method, result with labelled table, limitations/next ethical steps. Use large labels and speaker notes.

10. Export report to PDF if using a desktop editor, then reopen to inspect fonts, headings, figure order and readable text. If no exporter, label PDF NOT CREATED.

11. Have a reviewer use a checklist: Can they reproduce arithmetic? Locate citation metadata? Identify synthetic status? Understand limits without narration?



## 7. Worked result and checks

Correct model result: 'In a synthetic five-row dataset, mean=60 s and median=50 s. This illustrative discrepancy is partly driven by one 120 s value. No participant observations were made.'

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Prepare a new two-page report for invented help-desk waiting times 5,10,10,15 and 40 minutes plus a four-slide outline and explicit citation verification log.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Total=80 min, mean=16 min, median=(10+15)/2=12.5 min, range=35 min. The report should note the 40-minute outlier and avoid external generalizations.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Results written as recommendations without limitations; unmatched citations; poorly labelled figures; AI-generated references accepted without lookup; claiming exported PDF without inspection.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why begin with a clear outcome?** It lets you detect whether the exercise actually worked.
2. **Why separate sample evidence from real evidence?** Fictional data cannot support claims about people or an actual deployed system.
3. **How should an unperformed software action be recorded?** As **NOT RUN**, not PASS.
4. **What makes a claim reproducible?** Inputs, assumptions, steps, environment and expected checks are available.
5. **What must a good conclusion contain?** The specific result, correct scope, at least one limitation and an appropriately cautious claim.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** Avoid plagiarism and misrepresented authorship; disclose synthetic data and permitted assistance according to institutional policy.

## 14. References and next step

- **Next in this writing batch:** [RES-C](RES-C.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://apastyle.apa.org/style-grammar-guidelines/references

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.

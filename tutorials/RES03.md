# RES03: Ethical Data Collection, Sampling, Consent and Reproducibility

**Module ID:** RES03  
**Track / level:** Research Methods and Academic Computing · Level 4  
**Prerequisites:** [RES02](RES02.md), [RES01](RES01.md)  
**Practical outcome:** Prepare a consent-aware data-collection plan and correctly coded synthetic dataset.  
**Estimated time:** 5–7 hours  
**Primary tool:** Paper forms or spreadsheet/CSV editor  
**Cost / account / platform:** Free local spreadsheet, text editor or printed data dictionary; no live recruitment  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A tidy spreadsheet does not make a study ethical or representative. Decide whose data are needed, what permission is required and how missing or withdrawn records are handled before collection.

**See the end product first:** Prepare a consent-aware data-collection plan and correctly coded synthetic dataset. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [RES02](RES02.md), [RES01](RES01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Frame question and population"]
  B["Review consent and risks"]
  C["Choose sample plan"]
  D["Define minimal fields"]
  E["Create synthetic data"]
  F["Validate and preserve provenance"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Frame question and population; 2. Review consent and risks; 3. Choose sample plan; 4. Define minimal fields; 5. Create synthetic data; 6. Validate and preserve provenance. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Population | People or cases a question concerns | Adult trainees |
| Sample | Selected cases studied | A small invited group |
| Consent | Informed, voluntary agreement | Plain-language information and choice |
| Data dictionary | Definitions of dataset columns | task_seconds is a number |
| Missing value | Unknown or unrecorded field | Blank, not zero |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Paper forms or spreadsheet/CSV editor. Free local spreadsheet, text editor or printed data dictionary; no live recruitment. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Prepare a consent-aware data-collection plan and correctly coded synthetic dataset.

1. Use fictional school-library volunteers; write the purpose in two plain sentences and identify which adult cases would be eligible.

2. State sampling plan: convenience sampling recruits available volunteers and cannot support confident population-wide generalization. Propose an improved selection mechanism if needed.

3. Draft a participant information sheet specifying purpose, steps, time, voluntary nature, limits of confidentiality, retention and researcher contact. This is a teaching draft, not an ethics approval.

4. Identify decision authority: seek institutional research ethics approval where required; do not use students' compulsory grades or infer consent from silence.

5. Define five fields: case_id (random fictional label), group (A/B), completed (0/1), task_seconds (nonnegative number or blank) and aided (0/1). No names, NIN, telephone numbers or login credentials.

6. Enter **invented** CSV rows A01,A,1,40,0; A02,A,0,,0; B01,B,1,52,1; B02,B,1,31,0. Label this SYNTHETIC in file header or README, not inside numeric CSV columns.

7. Check ranges and types, permitted group values, unique case IDs, missing time on incomplete task and apparent contradictions. Keep raw untouched and create a separate cleaned copy.

8. Create a handling rule: blank task_seconds is missing; never turn it into 0 seconds. An aided completion must not be treated as independent success.

9. Write a reproducibility README with dataset schema, generation method, file encoding (UTF-8), analysis rules, exclusion decisions and expected output.

10. Define retention and deletion steps for any future approved study. Simulated withdrawal removes a fictional row and updates a change log; never alter real records without authorization.

11. Record who can view files and how access is restricted. For a paper classroom, place dummy sheets in a labelled envelope and log transfers.



## 7. Worked result and checks

Among the four fake rows, unassisted completions are A01 and B02: 2/4=50% of all records. One duration is missing, and aided B01 is not an independent completion.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Design a distinct imaginary three-day attendance study with six invented records, consent statement, eight-field dictionary, validity checks, withdrawal workflow and README.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Any valid design must clearly identify sampling bias, minimize personal data, make withdrawal/retention rules explicit, distinguish missing from zero and produce a raw-versus-cleaned data trail.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Using real participant identifiers; assuming a school survey needs no review; imputing blank as zero; overwriting raw data; calling convenience sampling random.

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

**Safety boundary:** No live participation, patient details, minors' records or identifiable data in the exercise. Where research touches people, institutional and jurisdictional rules govern consent and approval.

## 14. References and next step

- **Next in this writing batch:** [RES04](RES04.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.hhs.gov/ohrp/education-and-outreach/index.html

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.

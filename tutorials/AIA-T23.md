# AIA-T23: Label Studio: Annotate Practice Records with Consistent Rules

**Module ID:** AIA-T23  
**Specialization:** Applied AI · named-tool practical  
**Prerequisites:** [MLE02](MLE02.md), [AIA03](AIA03.md)  
**Observable objective:** Safely demonstrate a small task in Label Studio local or approved hosted instance and independently verify its output.  
**Duration:** 4–6 hours including independent variation  
**Platform:** Label Studio local or approved hosted instance; see current official documentation for supported versions and licence.  
**Offline and budget route:** Paper or local Python scripts where applicable; do not claim named framework use if only paper is completed.  
**Authorship status:** Fully written Markdown lesson; **actual named software and novice review NOT RUN** during writing.

## 1. Begin with a familiar example

Four fictional text snippets about printing requests must be assigned REQUEST or FEEDBACK labels with a documented rule.

**Expected end product:** Reference labels are R,F,R,F; fictional second rater R,F,F,F agrees on 3 of 4 = 75%. This is a teaching calculation, not a genuine measured annotator agreement.

A system that returns an answer is not automatically a reliable or authorized system. Our learner must know where inputs come from, how to test them and who approves any meaningful action.

## 2. Learning outcomes

You should be able to:
1. Identify exactly one tool, its purpose, prerequisites and supported environment.
2. Build a controlled practice input with a known expected result.
3. Follow small steps, retaining errors instead of hiding them.
4. Explain a simple diagram and independent validation check.
5. Rework the same task on changed fictional input and document limitations.

**Prerequisite refresh:** [MLE02](MLE02.md), [AIA03](AIA03.md).

## 3. Process and diagram

~~~mermaid
flowchart LR
  A["State fictional requirement"]
  B["Check permission and version"]
  C["Prepare bounded input"]
  D["Run/trace the tool"]
  E["Verify labels or calculations"]
  F["Review risks and evidence"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text equivalent:** 1. State fictional requirement; 2. Check permission and version; 3. Prepare bounded input; 4. Run/trace the tool; 5. Verify labels or calculations; 6. Review risks and evidence. The control route should be readable in print even when Mermaid is not rendered.

## 4. New words in plain English

| Term | Explanation | In this lab |
| --- | --- | --- |
| Dataset | Collection of practice records | Small fictional sentences/requests |
| Label | Expected correct category or result | REQUEST vs FEEDBACK |
| Baseline | Simple method to compare against | Paper lookup or calculator |
| Version | Specific software release | Actual installed package, if used |
| Validation | Checking rules on inputs and results | Reject bad type or unsupported claim |
| Trace | Steps of processing retained in order | Input → node → checked output |
| Evidence | Factually observed behaviour | PASS/FAIL/NOT RUN, not a guessed screenshot |

## 5. Prepare the tool and expected evidence

Use **Label Studio local or approved hosted instance** only in an owned/approved environment. Before installation, check actual OS/CPU/RAM, library compatibility, licences and any downloaded model weights. Create `practice-aia-t23` with dummy inputs and write what you expect **before** you execute anything.

If the software cannot be installed, do the same calculations and tracing on paper but clearly distinguish **conceptual competence** from **named tool proficiency**. Do not use student work, identifiable files, API keys or confidential data in a hosted experiment.

## 6. Guided task: follow and check each action

### Step 1. Define

Write four invented one-line snippets: 'Print 2 copies'; 'Thank you'; 'I need binding'; 'The process was confusing'.

**Checkpoint:** Label every practice record synthetic.

### Step 2. Prepare

Define label guide: REQUEST when asking for service; FEEDBACK when evaluating process; conflicts marked NEEDS_REVIEW.

**Checkpoint:** Note the expected state before moving on.

### Step 3. Check

Assign expected reference labels REQUEST, FEEDBACK, REQUEST, FEEDBACK *before* interacting with a tool.

**Checkpoint:** State how this operation can be checked independently.

### Step 4. Configure

Check Label Studio official setup, licences, account/hosted consent and whether a local option fits resource limits.

**Checkpoint:** Note the expected state before moving on.

### Step 5. Run

Create practice project named Fake Print Requests and import only the four synthetic snippets.

**Checkpoint:** State how this operation can be checked independently.

### Step 6. Verify

Configure text-classification labels REQUEST and FEEDBACK with visible descriptions; avoid opaque codes.

**Checkpoint:** Note the expected state before moving on.

### Step 7. Inspect

If a permitted second reviewer participates, collect independent labels without showing them expected answers first; do not fabricate an annotator.

**Checkpoint:** State how this operation can be checked independently.

### Step 8. Review

Use hypothetical alternate second-rater labels REQUEST, FEEDBACK, FEEDBACK, FEEDBACK to demonstrate agreement 3/4=75%.

**Checkpoint:** Note the expected state before moving on.

### Step 9. Document

Inspect disagreements and write adjudication rule; percentage agreement is not necessarily Cohen's kappa or proof of label quality.

**Checkpoint:** State how this operation can be checked independently.

### Step 10. Repeat

Export only dummy annotations if actually collected and record actual version, observed annotation count, consent and safe retention.

**Checkpoint:** Save a real output if observed, or explicitly mark tool test NOT RUN.



## 7. Worked example and answer inspection

**Worked result:** Reference labels are R,F,R,F; fictional second rater R,F,F,F agrees on 3 of 4 = 75%. This is a teaching calculation, not a genuine measured annotator agreement.

| Test | Expected result | Evidence status |
| --- | --- | --- |
| Permissions | Owned or authorized synthetic data | PASS / FAIL / NOT RUN |
| Correct example | Reproduces the worked result | PASS / FAIL / SIMULATED |
| Bad input or unsupported request | No silent acceptance or side effect | PASS / FAIL / NOT RUN |
| Actual platform run | Software identified and output recorded | PASS / FAIL / NOT RUN |
| Ethical/privacy gate | No leaked confidential data, no unapproved actions | PASS / FAIL / NOT RUN |

**Why this matters:** A fluent answer may still be incorrect. Model scores depend on datasets and labels; a one-query or one-screen demonstration never establishes operational safety or general reliability.

## 8. Try independently

**Changed exercise:** Annotate new fake records 'Need 5 pages', 'Slow service', 'Thanks', 'Bind my thesis' using rule; add ambiguous 'Can you help?' and write review policy.

Hand in (a) your input/source or invented dataset, (b) code/configuration or paper diagram, (c) expected and observed output, (d) one invalid case and expected safe response, (e) a short limitations note and (f) the honest table above.

**Model answer:** Labels REQUEST, FEEDBACK, FEEDBACK, REQUEST; 'Can you help?' needs ambiguity resolution based on rubric, not confident forced categorization.

## 9. Troubleshooting and common misconceptions

- Tool will not launch: check actual platform support, available memory, package compatibility and official installation guidance.
- Output differs from worked example: check data, versions, input formats, randomness and hidden model downloads before changing the answer key.
- Missing value: use a documented missing/error state, never zero by convenience.
- A framework reports success: separately check correctness, authorization, privacy and accessibility.
- Code or documentation appears current but will not import: use exact installed API reference; note **unverified syntax** where you only designed a workflow.
- Resource, account or access barrier: complete an honest paper equivalent and schedule separate device assessment.

**Safety boundary:** Annotation tools can expose unreviewed private data. Never import clinical records, identifiable students or confidential contracts for classroom practice.

## 10. Knowledge check and solutions

1. **What makes a lab repeatable?** Original inputs, tools/versions, ordered steps and observed or expected results.
2. **Why have a gold answer?** So evaluation does not use the generated result as its own judge.
3. **When is an answer unknown?** When given evidence cannot support the claim.
4. **What if a button or API differs?** Consult the current tool documentation and state version-specific differences.
5. **Does writing a workflow deploy it?** No; deployed and tested require independent evidence.

## 11. Assessment and marking

| Criterion | Marks |
| --- | ---: |
| Concepts, scope and prerequisites explained | 5 |
| Safety and data/licence checks | 5 |
| Correct guided example and diagram | 5 |
| Independent changed case | 5 |
| Error handling, limitations and verification | 5 |
| Clear reproducible evidence | 5 |
| **Total** | **30** |

**Target:** 24/30 with no critical privacy or authorization breach. A written paper exercise is never marked as a verified software run.

## 12. Offline route, accessibility and teaching notes

Provide text alternatives for every diagram, large print, descriptive headings and short instructions. Offer a guided class demo on a shared approved device where tool availability is limited. Avoid large forced downloads or creating consumer accounts for under-age learners. Check results with a real novice and version-specific software trial before marking classroom validation complete.

## 13. Official reading and curricular progress

**Official reference:** https://labelstud.io/guide/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Review status:** Written lesson only; app-version execution, domain expertise review and actual novice test still pending.

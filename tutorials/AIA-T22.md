# AIA-T22: Streamlit: Make an Honest Evaluation Dashboard

**Module ID:** AIA-T22  
**Specialization:** Applied AI · named-tool practical  
**Prerequisites:** [AIA-T20](AIA-T20.md), [SDE02](SDE02.md)  
**Observable objective:** Safely demonstrate a small task in Streamlit Python package and localhost browser and independently verify its output.  
**Duration:** 4–6 hours including independent variation  
**Platform:** Streamlit Python package and localhost browser; see current official documentation for supported versions and licence.  
**Offline and budget route:** Paper or local Python scripts where applicable; do not claim named framework use if only paper is completed.  
**Authorship status:** Fully written Markdown lesson; **actual named software and novice review NOT RUN** during writing.

## 1. Begin with a familiar example

Dashboard displays three synthetic retrieval predictions with hit@1=2/3 and warns 'Practice examples, not production metrics'.

**Expected end product:** Toy hit@1 is 66.7%. After replacing predicted Q2 C with B, it becomes 100% *on this invented three-row dataset only*.

A system that returns an answer is not automatically a reliable or authorized system. Our learner must know where inputs come from, how to test them and who approves any meaningful action.

## 2. Learning outcomes

You should be able to:
1. Identify exactly one tool, its purpose, prerequisites and supported environment.
2. Build a controlled practice input with a known expected result.
3. Follow small steps, retaining errors instead of hiding them.
4. Explain a simple diagram and independent validation check.
5. Rework the same task on changed fictional input and document limitations.

**Prerequisite refresh:** [AIA-T20](AIA-T20.md), [SDE02](SDE02.md).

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

Use **Streamlit Python package and localhost browser** only in an owned/approved environment. Before installation, check actual OS/CPU/RAM, library compatibility, licences and any downloaded model weights. Create `practice-aia-t22` with dummy inputs and write what you expect **before** you execute anything.

If the software cannot be installed, do the same calculations and tracing on paper but clearly distinguish **conceptual competence** from **named tool proficiency**. Do not use student work, identifiable files, API keys or confidential data in a hosted experiment.

## 6. Guided task: follow and check each action

### Step 1. Define

Write fixed gold IDs [A,B,C] and synthetic returned IDs [A,C,C], as a deliberately tiny labelled demonstration dataset.

**Checkpoint:** Label every practice record synthetic.

### Step 2. Prepare

Calculate by hand 2 correct out of 3 and show 66.7%; describe why small synthetic sample does not validate an AI assistant.

**Checkpoint:** Note the expected state before moving on.

### Step 3. Check

Create new venv, install Streamlit following official docs and check actual installed version or mark NOT RUN.

**Checkpoint:** State how this operation can be checked independently.

### Step 4. Configure

Write app.py with title, explanatory label, DataFrame or table of question/gold/predicted/correct columns, and metric of 66.7%.

**Checkpoint:** Note the expected state before moving on.

### Step 5. Run

Run streamlit run app.py in an approved local environment and open localhost address if tool starts.

**Checkpoint:** State how this operation can be checked independently.

### Step 6. Verify

Verify one wrong row Q2 is visible, graph/tabular labels readable, and that summary agrees with per-row data.

**Checkpoint:** Note the expected state before moving on.

### Step 7. Inspect

Change prediction for Q2 to B and check expected all-correct 3/3=100% on toy dataset; avoid implying production quality.

**Checkpoint:** State how this operation can be checked independently.

### Step 8. Review

Add statement of limitations: possible gold-label errors, data leakage, tiny sample and no model execution.

**Checkpoint:** Note the expected state before moving on.

### Step 9. Document

Check that page has no export of personal training records and that no public sharing settings were enabled.

**Checkpoint:** State how this operation can be checked independently.

### Step 10. Repeat

Save code, expected screenshot description, actual run status and test plan for larger real authorized evaluation dataset.

**Checkpoint:** Save a real output if observed, or explicitly mark tool test NOT RUN.

### Optional local Python component

~~~python
import streamlit as st

gold = ['A', 'B', 'C']
pred = ['A', 'C', 'C']
rows = [{'question': i+1, 'gold': a, 'predicted': b, 'correct': a == b}
        for i, (a, b) in enumerate(zip(gold, pred))]
score = sum(r['correct'] for r in rows) / len(rows)
st.title('Synthetic retrieval checks')
st.caption('Practice values only; not live model performance.')
st.metric('Top-1 hit rate', f'{score:.1%}')
st.table(rows)
~~~

Do not mistake a code example for a successful execution. When installing the named framework, confirm its current APIs against the official documentation rather than treating any illustrative snippet as universally compatible.


## 7. Worked example and answer inspection

**Worked result:** Toy hit@1 is 66.7%. After replacing predicted Q2 C with B, it becomes 100% *on this invented three-row dataset only*.

| Test | Expected result | Evidence status |
| --- | --- | --- |
| Permissions | Owned or authorized synthetic data | PASS / FAIL / NOT RUN |
| Correct example | Reproduces the worked result | PASS / FAIL / SIMULATED |
| Bad input or unsupported request | No silent acceptance or side effect | PASS / FAIL / NOT RUN |
| Actual platform run | Software identified and output recorded | PASS / FAIL / NOT RUN |
| Ethical/privacy gate | No leaked confidential data, no unapproved actions | PASS / FAIL / NOT RUN |

**Why this matters:** A fluent answer may still be incorrect. Model scores depend on datasets and labels; a one-query or one-screen demonstration never establishes operational safety or general reliability.

## 8. Try independently

**Changed exercise:** Make dashboard for gold [A,B,C,D] versus pred [A,B,D,D]; compute metric and identify wrong row, include alternative accessible text table.

Hand in (a) your input/source or invented dataset, (b) code/configuration or paper diagram, (c) expected and observed output, (d) one invalid case and expected safe response, (e) a short limitations note and (f) the honest table above.

**Model answer:** 3 correct out of 4 => 75%; Q3 wrong. Include source-labelled toy disclaimer and never fabricate real screen capture.

## 9. Troubleshooting and common misconceptions

- Tool will not launch: check actual platform support, available memory, package compatibility and official installation guidance.
- Output differs from worked example: check data, versions, input formats, randomness and hidden model downloads before changing the answer key.
- Missing value: use a documented missing/error state, never zero by convenience.
- A framework reports success: separately check correctness, authorization, privacy and accessibility.
- Code or documentation appears current but will not import: use exact installed API reference; note **unverified syntax** where you only designed a workflow.
- Resource, account or access barrier: complete an honest paper equivalent and schedule separate device assessment.

**Safety boundary:** Dashboards can make tiny or biased samples look decisive. Avoid hosting logs or private student data and never assert model accuracy without real test data.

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

**Official reference:** https://docs.streamlit.io/get-started  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Review status:** Written lesson only; app-version execution, domain expertise review and actual novice test still pending.

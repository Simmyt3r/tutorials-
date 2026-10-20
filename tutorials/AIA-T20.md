# AIA-T20: Ragas and Offline Evaluation: Measure Retrieval and Grounding

**Module ID:** AIA-T20  
**Specialization:** Applied AI · named-tool practical  
**Prerequisites:** [AIA-T19](AIA-T19.md), [AIA05](AIA05.md)  
**Observable objective:** Safely demonstrate a small task in Local Python metric script; Ragas evaluation optional when supported and independently verify its output.  
**Duration:** 4–6 hours including independent variation  
**Platform:** Local Python metric script; Ragas evaluation optional when supported; see current official documentation for supported versions and licence.  
**Offline and budget route:** Paper or local Python scripts where applicable; do not claim named framework use if only paper is completed.  
**Authorship status:** Fully written Markdown lesson; **actual named software and novice review NOT RUN** during writing.

## 1. Begin with a familiar example

Three invented questions with gold relevant document IDs. At top-1, two are correct and one incorrect; precision@1/accuracy@1=2/3≈66.7%.

**Expected end product:** Predicted [A,C,C] versus gold [A,B,C] is 2/3=66.7% top-1 hits. A separate two-claim answer needs both A and B to support both claims.

A system that returns an answer is not automatically a reliable or authorized system. Our learner must know where inputs come from, how to test them and who approves any meaningful action.

## 2. Learning outcomes

You should be able to:
1. Identify exactly one tool, its purpose, prerequisites and supported environment.
2. Build a controlled practice input with a known expected result.
3. Follow small steps, retaining errors instead of hiding them.
4. Explain a simple diagram and independent validation check.
5. Rework the same task on changed fictional input and document limitations.

**Prerequisite refresh:** [AIA-T19](AIA-T19.md), [AIA05](AIA05.md).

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

Use **Local Python metric script; Ragas evaluation optional when supported** only in an owned/approved environment. Before installation, check actual OS/CPU/RAM, library compatibility, licences and any downloaded model weights. Create `practice-aia-t20` with dummy inputs and write what you expect **before** you execute anything.

If the software cannot be installed, do the same calculations and tracing on paper but clearly distinguish **conceptual competence** from **named tool proficiency**. Do not use student work, identifiable files, API keys or confidential data in a hosted experiment.

## 6. Guided task: follow and check each action

### Step 1. Define

Create tiny gold table: Q1 source A, Q2 source B, Q3 source C, using invented notes from the prior lesson.

**Checkpoint:** Label every practice record synthetic.

### Step 2. Prepare

Define predicted top-1 IDs [A, C, C] and keep it explicit that these are *synthetic*, not observed vector-search results.

**Checkpoint:** Note the expected state before moving on.

### Step 3. Check

Count correct Q1 and Q3 (2), incorrect Q2 (1); calculate top-1 hit rate 2/3≈66.7%.

**Checkpoint:** State how this operation can be checked independently.

### Step 4. Configure

Define retrieval precision@k separately from claim faithfulness: relevant retrieved document ranking is not the same as whether answer statements are grounded.

**Checkpoint:** Note the expected state before moving on.

### Step 5. Run

For answer example 'Lab starts Monday 09:00 in Lab 2', split into claims and check support against notes A and B.

**Checkpoint:** State how this operation can be checked independently.

### Step 6. Verify

Review current Ragas metrics documentation for configured LLM/provider requirements and cost; choose deterministic offline check by default.

**Checkpoint:** Note the expected state before moving on.

### Step 7. Inspect

Run local Python script if available, verify computed numerator and denominator, and report observed interpreter version or NOT RUN.

**Checkpoint:** State how this operation can be checked independently.

### Step 8. Review

Test all-wrong predictions [B,C,A] and check hit rate is 0 rather than false division or inflated score.

**Checkpoint:** Note the expected state before moving on.

### Step 9. Document

Investigate leakage: do not build gold labels from the system's own generated answers; have a reviewer check intended IDs.

**Checkpoint:** State how this operation can be checked independently.

### Step 10. Repeat

Record sample-size limitation, missing-answer policy, versioned dataset, model configuration and whether any LLM-based Ragas metric was actually executed.

**Checkpoint:** Save a real output if observed, or explicitly mark tool test NOT RUN.

### Optional local Python component

~~~python
gold = ['A', 'B', 'C']
predicted = ['A', 'C', 'C']
assert len(gold) == len(predicted) and gold
hits = sum(a == b for a, b in zip(gold, predicted))
print(f'hit@1: {hits}/{len(gold)} = {hits/len(gold):.1%}')
~~~

Do not mistake a code example for a successful execution. When installing the named framework, confirm its current APIs against the official documentation rather than treating any illustrative snippet as universally compatible.


## 7. Worked example and answer inspection

**Worked result:** Predicted [A,C,C] versus gold [A,B,C] is 2/3=66.7% top-1 hits. A separate two-claim answer needs both A and B to support both claims.

| Test | Expected result | Evidence status |
| --- | --- | --- |
| Permissions | Owned or authorized synthetic data | PASS / FAIL / NOT RUN |
| Correct example | Reproduces the worked result | PASS / FAIL / SIMULATED |
| Bad input or unsupported request | No silent acceptance or side effect | PASS / FAIL / NOT RUN |
| Actual platform run | Software identified and output recorded | PASS / FAIL / NOT RUN |
| Ethical/privacy gate | No leaked confidential data, no unapproved actions | PASS / FAIL / NOT RUN |

**Why this matters:** A fluent answer may still be incorrect. Model scores depend on datasets and labels; a one-query or one-screen demonstration never establishes operational safety or general reliability.

## 8. Try independently

**Changed exercise:** For gold [A,B,C,D] and predicted [A,C,C,B], compute top-1 accuracy, identify errors and explain why a claim-faithfulness score is a different metric.

Hand in (a) your input/source or invented dataset, (b) code/configuration or paper diagram, (c) expected and observed output, (d) one invalid case and expected safe response, (e) a short limitations note and (f) the honest table above.

**Model answer:** Correct positions Q1 and Q3 => 2/4=50%. Q2 and Q4 are wrong; no model-quality generalization from four invented queries.

## 9. Troubleshooting and common misconceptions

- Tool will not launch: check actual platform support, available memory, package compatibility and official installation guidance.
- Output differs from worked example: check data, versions, input formats, randomness and hidden model downloads before changing the answer key.
- Missing value: use a documented missing/error state, never zero by convenience.
- A framework reports success: separately check correctness, authorization, privacy and accessibility.
- Code or documentation appears current but will not import: use exact installed API reference; note **unverified syntax** where you only designed a workflow.
- Resource, account or access barrier: complete an honest paper equivalent and schedule separate device assessment.

**Safety boundary:** Automated LLM-as-judge metrics can vary, cost money and mis-grade truth. Clearly separate manually computed evaluation from an executed Ragas library run.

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

**Official reference:** https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Review status:** Written lesson only; app-version execution, domain expertise review and actual novice test still pending.

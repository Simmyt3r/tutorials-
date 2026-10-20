# AIR-T03: Hugging Face Datasets: Load, Inspect and Document a Tiny CSV

**ID:** AIR-T03  
**Track:** AI Research, Training and MLOps · one-tool practical  
**Required prior lessons:** [AIR02](AIR02.md), [RES03](RES03.md), [SDE-T03](SDE-T03.md)  
**Outcome:** Prepare a safe, testable Hugging Face Datasets Python package, loading an owned local CSV practical, explain its real outputs or label it NOT RUN, and independently complete a variation.  
**Expected time:** 4–7 hours of demonstration, doing, assessment and review.  
**Device:** CPU-capable computer appropriate to named tool; paper/model-simulation route for low-resource learners.  
**Cost:** No forced paid account, hosted GPU, blockchain wallet or live payment.  
**Status:** Standalone Markdown authored; actual versions, tool execution and novice classroom evidence pending.

## 1. Why should I learn this?

Mini dataset has 6 toy labelled text rows, three POS and three NEG. Load only this locally authored CSV and record row count, types, licences and split policy.

**Finished artifact:** Expected input size is six fictional records with text,label columns and POS=3, NEG=3. Counts are specified by source, not evidence of a live import.

For real research and engineering, credibility comes from repeatable input, an honest measured result and documented limitations. This lesson deliberately distinguishes *made-up numbers for arithmetic* from actual training metrics, deployments and observed software behaviour.

## 2. Observable learning objectives

Learners should be able to (1) identify the tool and required environment, (2) draw the workflow, (3) create an appropriate synthetic input, (4) check one successful and one failing outcome, (5) solve an independent altered case, and (6) explain what cannot be concluded from toy results.

**Bridge for beginners:** [AIR02](AIR02.md), [RES03](RES03.md), [SDE-T03](SDE-T03.md). An ID refers to authored curriculum, not proof a student has passed.

## 3. Visual overview with readable equivalent

~~~mermaid
flowchart LR
  A["Explain synthetic problem"]
  B["Record tool/version and safety"]
  C["Create practice inputs"]
  D["Perform guided test"]
  E["Compare to expected result"]
  F["Review and preserve evidence"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Accessible text description:** 1. Explain synthetic problem; 2. Record tool/version and safety; 3. Create practice inputs; 4. Perform guided test; 5. Compare to expected result; 6. Review and preserve evidence. If the diagram cannot render, the steps remain complete in text.

## 4. New vocabulary

| Term | Meaning for a first-time learner | Check |
| --- | --- | --- |
| Synthetic | Invented practice information | Confirm it was not taken from real people |
| Experiment | Defined procedure and its results | Specify inputs and version |
| Training | Updating model parameters with examples | Not the same as an inference request |
| Validation | Separate evidence used to judge quality | Must not duplicate training sample |
| Baseline | Comparison method | Hand arithmetic or fixed simple model |
| Metric | Numerical description of a result | What data and denominator? |
| Reproduction | Repeating method with recorded setup | Record code, data, seed, version |
| Artifact | Saved output that another person can check | Log, file, graph, contract |

## 5. Equipment, installation and permissions

Use **Hugging Face Datasets Python package, loading an owned local CSV** only on an authorized computer and supported release. Verify actual package/runtime versions before any claims of successful execution. Do not download large models without checking available memory, storage, power and bandwidth; use an offline conceptual alternative when needed.

Create `practice-air-t03` with only fictional data. Real personal data, secret keys and private organizational content are prohibited in this practice. For deployment/inference tools, default to localhost or in-browser sandbox and no public hosting.

**Special safeguard:** Always review dataset licenses, consent and personal data. A sample may have a trusted package name yet still include unsuitable content.

## 6. Guided hands-on task

### 1. Write expected output

Create practice.csv with header text,label and six synthetic training sentences written by learner, not downloaded from private chats.

**Checkpoint:** Check the input is fictional and explicitly labelled.

### 2. Prepare practice dataset

Write intended label set POS, NEG and count by hand, choosing three examples of each.

**Checkpoint:** Write the expected result before using the tool.

### 3. Choose authorized runtime

Review datasets library installation and supported Python version in a venv; use local CSV to avoid unlicensed external downloads.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 4. Inspect compatibility

Call load_dataset('csv', data_files='practice.csv', split='train') or version-appropriate documented equivalent.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 5. Build small project

Inspect len(dataset), column_names, first and last records, label frequencies and missing values. Record actual outputs only if executed.

**Checkpoint:** Write the expected result before using the tool.

### 6. Run permitted operation

Check that label values exactly match allowed set and no empty text. Reject or document invalid rows.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 7. Compare actual results

Write metadata card for source ownership, collection process (fictional), intended demo use, licence, privacy and class limitations.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 8. Test a failure

Divide into train/test by stable deterministic IDs or seeded splitting; do not leak same text into both.

**Checkpoint:** Write the expected result before using the tool.

### 9. Preserve evidence

Explain why a random split of only six rows has high uncertainty and why deduplication matters.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 10. Summarize for a novice

Export dataset card and reproducible loading notes; record package version and NOT RUN for unavailable tool action.

**Checkpoint:** Mark actual operation PASS, FAIL or NOT RUN honestly.

### Reproducible practice code (where appropriate)

~~~python
from datasets import load_dataset

data = load_dataset('csv', data_files='practice.csv', split='train')
print('rows:', len(data))
print('columns:', data.column_names)
print('first row:', data[0])
~~~

Copy code only into an owned practice environment. The presence of code is not a substitute for actual runtime execution, current package compatibility checks or source/licence review.


## 7. Worked example and evidence

**Expected answer:** Expected input size is six fictional records with text,label columns and POS=3, NEG=3. Counts are specified by source, not evidence of a live import.

| Check | Expected | Truthful evidence state |
| --- | --- | --- |
| Source/data permission | Synthetic data / authorized VM | PASS / FAIL / NOT RUN |
| Core method | Follows written algorithm | PASS / FAIL / SIMULATED |
| Result | Matches expected arithmetic/state | PASS / FAIL / NOT RUN |
| Failure/boundary | Handled without unsafe side effects | PASS / FAIL / NOT RUN |
| Version, resources and licences | Documented actual state | VERIFIED / NOT CHECKED |

A metric should say whether it came from a fabricated demonstration, actual model evaluation or manual arithmetic. A line of sample code is not a measurement.

## 8. Independent exercise and solution

**Do the task without copying:** Prepare eight fictional records, five REQUEST and three FEEDBACK, then plan validation checks for labels and one blank text row.

**Expected independent answer:** Eight rows before introducing blank. A blank row should be rejected/flagged and total accepted records explicitly recalculated.

**Deliverables:** Source or diagram, reproducibility table, actual run results if observed, arithmetic/logic answer, two errors/boundaries, access/privacy note, and explicit NO LIVE RUN if applicable.

## 9. Troubleshooting, ethics and limitations

| Problem | Likely cause | Correct response |
| --- | --- | --- |
| Package can't install or import | Incompatible Python/runtime/OS | Check official supported versions; mark NOT RUN |
| CPU or memory runs out | Model/tool too large | Use smaller supported example or paper route |
| Strong result on tiny data | Leakage, bias or chance | Re-evaluate on truly separate data and disclose limits |
| Metric appears inconsistent | Incorrect denominator/label/split | Recompute by hand and inspect dataset provenance |
| Account/cloud requests payment or data | Access/permissions unmet | Never force paid or sensitive upload; use local plan |
| Unwanted external operation | Network/key or deployment permissions missing | Stop; don't bypass controls |

**Tool-specific limit:** Always review dataset licenses, consent and personal data. A sample may have a trusted package name yet still include unsuitable content.

## 10. Five self-test questions and answers

1. **What is required before tool use?** Correct permission, safe dummy data and supported environment.
2. **Why record tool and dataset versions?** To distinguish reproduction from guesswork.
3. **Is a number printed in a draft an actual model evaluation?** Not without recorded execution and evidence.
4. **What should an invalid input or denied operation do?** Fail safely and transparently.
5. **Does one small successful case prove production readiness?** No, broader tests, expertise and approval are still needed.

## 11. Assessment rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Accurate tool purpose and vocabulary | 5 |
| Safe setup and diagram plus text alternative | 5 |
| Guided example correct and reproducible | 5 |
| Changed independent task | 5 |
| Failure/ethics/limitations analysis | 5 |
| Honest evidence, sources and version details | 5 |
| **Total** | **30** |

Suggested mastery: 24/30 without unsafe practices. Separate paper-based conceptual understanding from live named-tool competence.

## 12. Offline, accessibility and facilitator guidance

Offer printed arithmetic, diagram descriptions, large fonts, keyboard navigation, a shared test computer only when authorized and an explicit no-account alternative. Explain complex concepts with familiar school/shop problems before introducing package management or cloud model training. A real beginner study with informed consent and current software-version checks is still required before marking this resource classroom validated.

## 13. Reference and progression

**Official guide:** https://huggingface.co/docs/datasets/loading  
**Checklist:** [TODO](../TODO.md) · **Graph:** [Tutorial Graph](../tutorial%20graph.md).

**Release boundary:** Written module is authored; actual model training, cloud tracking, Remix compilation and novice testing have not been executed or verified by the author.

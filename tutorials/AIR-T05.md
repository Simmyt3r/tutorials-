# AIR-T05: MLflow: Record Two Reproducible Toy Experiments and Compare Runs

**ID:** AIR-T05  
**Track:** AI Research, Training and MLOps · one-tool practical  
**Required prior lessons:** [AIR05](AIR05.md), [AIR-T01](AIR-T01.md), [SDE-T03](SDE-T03.md)  
**Outcome:** Prepare a safe, testable MLflow local experiment tracking with a Python venv practical, explain its real outputs or label it NOT RUN, and independently complete a variation.  
**Expected time:** 4–7 hours of demonstration, doing, assessment and review.  
**Device:** CPU-capable computer appropriate to named tool; paper/model-simulation route for low-resource learners.  
**Cost:** No forced paid account, hosted GPU, blockchain wallet or live payment.  
**Status:** Standalone Markdown authored; actual versions, tool execution and novice classroom evidence pending.

## 1. Why should I learn this?

Two fictional baselines predict positive examples, with invented validation accuracies 0.50 and 0.75. Learner logs those as synthetic metrics, not observed model quality.

**Finished artifact:** Invented baseline B accuracy 0.75 versus A 0.50, numerical improvement 0.25 (25 percentage points), not '50% points'. These are demonstration metrics only.

For real research and engineering, credibility comes from repeatable input, an honest measured result and documented limitations. This lesson deliberately distinguishes *made-up numbers for arithmetic* from actual training metrics, deployments and observed software behaviour.

## 2. Observable learning objectives

Learners should be able to (1) identify the tool and required environment, (2) draw the workflow, (3) create an appropriate synthetic input, (4) check one successful and one failing outcome, (5) solve an independent altered case, and (6) explain what cannot be concluded from toy results.

**Bridge for beginners:** [AIR05](AIR05.md), [AIR-T01](AIR-T01.md), [SDE-T03](SDE-T03.md). An ID refers to authored curriculum, not proof a student has passed.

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

Use **MLflow local experiment tracking with a Python venv** only on an authorized computer and supported release. Verify actual package/runtime versions before any claims of successful execution. Do not download large models without checking available memory, storage, power and bandwidth; use an offline conceptual alternative when needed.

Create `practice-air-t05` with only fictional data. Real personal data, secret keys and private organizational content are prohibited in this practice. For deployment/inference tools, default to localhost or in-browser sandbox and no public hosting.

**Special safeguard:** Tracking systems can store parameters, logs and artifacts. Never log secrets, actual personal data or private training inputs.

## 6. Guided hands-on task

### 1. Write expected output

Define exercise experiment name practice-model-comparison with seed and synthetic params model=baseline_A/B and threshold=0.4/0.5.

**Checkpoint:** Check the input is fictional and explicitly labelled.

### 2. Prepare practice dataset

Write expected metric table A accuracy=0.50, B accuracy=0.75 with a huge 'SIMULATED, NOT TRAINED' status.

**Checkpoint:** Write the expected result before using the tool.

### 3. Choose authorized runtime

Review MLflow tracking docs and current local backend defaults; select a private local URI or file-backed tracking store as officially supported.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 4. Inspect compatibility

Create venv and install compatible MLflow only if authorized and device capable; record actual version.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 5. Build small project

Use mlflow.set_experiment on local tracking backend, then log parameters and metrics for run A with run name baseline_A.

**Checkpoint:** Write the expected result before using the tool.

### 6. Run permitted operation

Repeat for run B with distinct threshold; never mix evaluation rows or accidentally overwrite previous run data.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 7. Compare actual results

Open local UI if supported and observe run comparison table. Avoid serving tracking data on a public interface.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 8. Test a failure

Sort by validation_accuracy and confirm toy values show B greater than A by 0.25; report this as an invented comparison, not validated model selection.

**Checkpoint:** Write the expected result before using the tool.

### 9. Preserve evidence

Log a clear notes/artifact file stating data was invented, no model trained, plus package/OS status.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 10. Summarize for a novice

Describe how genuine experiments would require dataset hash, split, code version, seeds, metrics from actual evaluation and proper access controls.

**Checkpoint:** Mark actual operation PASS, FAIL or NOT RUN honestly.

### Reproducible practice code (where appropriate)

~~~python
import mlflow

mlflow.set_experiment('synthetic-training-demo')
for name, threshold, score in [('A', 0.4, 0.50), ('B', 0.5, 0.75)]:
    with mlflow.start_run(run_name='baseline_' + name):
        mlflow.log_param('threshold', threshold)
        mlflow.log_param('synthetic_example', 'yes')
        mlflow.log_metric('toy_validation_accuracy', score)
~~~

Copy code only into an owned practice environment. The presence of code is not a substitute for actual runtime execution, current package compatibility checks or source/licence review.


## 7. Worked example and evidence

**Expected answer:** Invented baseline B accuracy 0.75 versus A 0.50, numerical improvement 0.25 (25 percentage points), not '50% points'. These are demonstration metrics only.

| Check | Expected | Truthful evidence state |
| --- | --- | --- |
| Source/data permission | Synthetic data / authorized VM | PASS / FAIL / NOT RUN |
| Core method | Follows written algorithm | PASS / FAIL / SIMULATED |
| Result | Matches expected arithmetic/state | PASS / FAIL / NOT RUN |
| Failure/boundary | Handled without unsafe side effects | PASS / FAIL / NOT RUN |
| Version, resources and licences | Documented actual state | VERIFIED / NOT CHECKED |

A metric should say whether it came from a fabricated demonstration, actual model evaluation or manual arithmetic. A line of sample code is not a measurement.

## 8. Independent exercise and solution

**Do the task without copying:** Log two further toy runs with latencies 100ms and 70ms and invented accuracy 0.60 and 0.58; state why lower latency may trade off with accuracy and specify evidence limitations.

**Expected independent answer:** Run with 70ms is 30ms faster but 0.02 accuracy lower; which to choose depends on task needs and actual test validity.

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

**Tool-specific limit:** Tracking systems can store parameters, logs and artifacts. Never log secrets, actual personal data or private training inputs.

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

**Official guide:** https://mlflow.org/docs/latest/ml/tracking/  
**Checklist:** [TODO](../TODO.md) · **Graph:** [Tutorial Graph](../tutorial%20graph.md).

**Release boundary:** Written module is authored; actual model training, cloud tracking, Remix compilation and novice testing have not been executed or verified by the author.

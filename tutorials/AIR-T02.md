# AIR-T02: TensorFlow/Keras: Train a Toy Numeric Classifier with Validation

**ID:** AIR-T02  
**Track:** AI Research, Training and MLOps · one-tool practical  
**Required prior lessons:** [AIR03](AIR03.md), [MAT03](MAT03.md), [SDE-T03](SDE-T03.md)  
**Outcome:** Prepare a safe, testable TensorFlow with Keras on compatible CPU; spreadsheet logistic interpretation fallback practical, explain its real outputs or label it NOT RUN, and independently complete a variation.  
**Expected time:** 4–7 hours of demonstration, doing, assessment and review.  
**Device:** CPU-capable computer appropriate to named tool; paper/model-simulation route for low-resource learners.  
**Cost:** No forced paid account, hosted GPU, blockchain wallet or live payment.  
**Status:** Standalone Markdown authored; actual versions, tool execution and novice classroom evidence pending.

## 1. Why should I learn this?

Invent eight numeric practice cases where x values 0–7 are classified 0 when x<4 and 1 when x≥4. Keep a train/validation split before any tuning.

**Finished artifact:** Gold labels are [0,0,0,0,1,1,1,1]. Threshold rule labels x=6 and x=7 as 1. Those are toy reference labels, not observed Keras predictions.

For real research and engineering, credibility comes from repeatable input, an honest measured result and documented limitations. This lesson deliberately distinguishes *made-up numbers for arithmetic* from actual training metrics, deployments and observed software behaviour.

## 2. Observable learning objectives

Learners should be able to (1) identify the tool and required environment, (2) draw the workflow, (3) create an appropriate synthetic input, (4) check one successful and one failing outcome, (5) solve an independent altered case, and (6) explain what cannot be concluded from toy results.

**Bridge for beginners:** [AIR03](AIR03.md), [MAT03](MAT03.md), [SDE-T03](SDE-T03.md). An ID refers to authored curriculum, not proof a student has passed.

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

Use **TensorFlow with Keras on compatible CPU; spreadsheet logistic interpretation fallback** only on an authorized computer and supported release. Verify actual package/runtime versions before any claims of successful execution. Do not download large models without checking available memory, storage, power and bandwidth; use an offline conceptual alternative when needed.

Create `practice-air-t02` with only fictional data. Real personal data, secret keys and private organizational content are prohibited in this practice. For deployment/inference tools, default to localhost or in-browser sandbox and no public hosting.

**Special safeguard:** Never use this model for medical triage, credit decisions or other high-impact actions. Small synthetic validation is not independent real-world testing.

## 6. Guided hands-on task

### 1. Write expected output

Write eight invented feature/label pairs: x0..7 and labels 0,0,0,0,1,1,1,1. This is not a real classification dataset.

**Checkpoint:** Check the input is fictional and explicitly labelled.

### 2. Prepare practice dataset

Choose train inputs [0,1,2,3,4,5] and held-out validation [6,7], but explain why the split is unrepresentative and could inflate results.

**Checkpoint:** Write the expected result before using the tool.

### 3. Choose authorized runtime

Define feature scaling and label meaning without claiming numbers generalize outside the toy task.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 4. Inspect compatibility

Check supported Python/TensorFlow/Keras and CPU requirements; do not assume current releases run on every Windows/Linux version.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 5. Build small project

In an isolated environment, build simple one-input Dense(1, activation='sigmoid') with binary crossentropy and a supported optimizer.

**Checkpoint:** Write the expected result before using the tool.

### 6. Run permitted operation

Fit a small bounded number of epochs and record actual loss/validation predictions if run; do not report a fabricated achieved accuracy.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 7. Compare actual results

Write classification decision threshold of predicted probability ≥0.5 for positive, and show it is a design choice rather than universal.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 8. Test a failure

Check held-out [6,7] against gold [1,1] and explicitly explain why two validation points cannot prove deployment-ready accuracy.

**Checkpoint:** Write the expected result before using the tool.

### 9. Preserve evidence

Add a second negative held-out case in a redesigned split to test both classes, then compare uncertainty and data leakage.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 10. Summarize for a novice

Write model card summarizing data source, intended use, known limitations, accessibility and package/version evidence.

**Checkpoint:** Mark actual operation PASS, FAIL or NOT RUN honestly.



## 7. Worked example and evidence

**Expected answer:** Gold labels are [0,0,0,0,1,1,1,1]. Threshold rule labels x=6 and x=7 as 1. Those are toy reference labels, not observed Keras predictions.

| Check | Expected | Truthful evidence state |
| --- | --- | --- |
| Source/data permission | Synthetic data / authorized VM | PASS / FAIL / NOT RUN |
| Core method | Follows written algorithm | PASS / FAIL / SIMULATED |
| Result | Matches expected arithmetic/state | PASS / FAIL / NOT RUN |
| Failure/boundary | Handled without unsafe side effects | PASS / FAIL / NOT RUN |
| Version, resources and licences | Documented actual state | VERIFIED / NOT CHECKED |

A metric should say whether it came from a fabricated demonstration, actual model evaluation or manual arithmetic. A line of sample code is not a measurement.

## 8. Independent exercise and solution

**Do the task without copying:** Design binary toy rule x≥3 on x=[0,1,2,3,4,5]. Hold out x=1 and x=4 and state expected labels and why each class should appear in validation.

**Expected independent answer:** Expected validation labels for 1 and 4 are [0,1]. A two-case validation cannot establish reliable accuracy.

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

**Tool-specific limit:** Never use this model for medical triage, credit decisions or other high-impact actions. Small synthetic validation is not independent real-world testing.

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

**Official guide:** https://www.tensorflow.org/guide/keras  
**Checklist:** [TODO](../TODO.md) · **Graph:** [Tutorial Graph](../tutorial%20graph.md).

**Release boundary:** Written module is authored; actual model training, cloud tracking, Remix compilation and novice testing have not been executed or verified by the author.

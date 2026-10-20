# AIR-T01: PyTorch: Fit a Tiny Linear Model and Inspect Every Training Step

**ID:** AIR-T01  
**Track:** AI Research, Training and MLOps · one-tool practical  
**Required prior lessons:** [AIR03](AIR03.md), [MAT04](MAT04.md), [SDE-T03](SDE-T03.md)  
**Outcome:** Prepare a safe, testable PyTorch CPU-only Python environment; calculator alternative practical, explain its real outputs or label it NOT RUN, and independently complete a variation.  
**Expected time:** 4–7 hours of demonstration, doing, assessment and review.  
**Device:** CPU-capable computer appropriate to named tool; paper/model-simulation route for low-resource learners.  
**Cost:** No forced paid account, hosted GPU, blockchain wallet or live payment.  
**Status:** Standalone Markdown authored; actual versions, tool execution and novice classroom evidence pending.

## 1. Why should I learn this?

A fictional teaching dataset has x=[1,2,3] and y=[2,4,6]. Learn one-parameter mapping y≈w×x without treating it as production evidence.

**Finished artifact:** Ideal w=2 produces y=[2,4,6] exactly and predicts 8 for x=4. At w=0 the average squared error is (4+16+36)/3=18.6667. Actual optimizer convergence has NOT been measured.

For real research and engineering, credibility comes from repeatable input, an honest measured result and documented limitations. This lesson deliberately distinguishes *made-up numbers for arithmetic* from actual training metrics, deployments and observed software behaviour.

## 2. Observable learning objectives

Learners should be able to (1) identify the tool and required environment, (2) draw the workflow, (3) create an appropriate synthetic input, (4) check one successful and one failing outcome, (5) solve an independent altered case, and (6) explain what cannot be concluded from toy results.

**Bridge for beginners:** [AIR03](AIR03.md), [MAT04](MAT04.md), [SDE-T03](SDE-T03.md). An ID refers to authored curriculum, not proof a student has passed.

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

Use **PyTorch CPU-only Python environment; calculator alternative** only on an authorized computer and supported release. Verify actual package/runtime versions before any claims of successful execution. Do not download large models without checking available memory, storage, power and bandwidth; use an offline conceptual alternative when needed.

Create `practice-air-t01` with only fictional data. Real personal data, secret keys and private organizational content are prohibited in this practice. For deployment/inference tools, default to localhost or in-browser sandbox and no public hosting.

**Special safeguard:** Training with tiny synthetic points is only a lesson, not statistical evidence. Do not copy GPUs, model weights or data from sources without licences.

## 6. Guided hands-on task

### 1. Write expected output

Write tiny invented input pairs (1,2),(2,4),(3,6) and predict exact ideal parameter w=2 before running code.

**Checkpoint:** Check the input is fictional and explicitly labelled.

### 2. Prepare practice dataset

Explain tensor as numeric array and scalar parameter w, unlike a training text prompt. Draw data→prediction→error→gradient→update.

**Checkpoint:** Write the expected result before using the tool.

### 3. Choose authorized runtime

Use a CPU-capable approved Python venv and review official PyTorch installation matrix for actual OS/Python support, not a guessed pip command.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 4. Inspect compatibility

Install appropriate build only if machine resources permit; record installed torch version and device if observed.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 5. Build small project

Create tensors of floating-point inputs x=[1,2,3], labels y=[2,4,6], and a scalar trainable weight initialized at 0.

**Checkpoint:** Write the expected result before using the tool.

### 6. Run permitted operation

Compute predictions = w*x and mean squared error; at w=0, expected mean (4+16+36)/3 = 56/3≈18.667.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 7. Compare actual results

Use optimizer SGD and a deliberately small learning rate; call zero_grad, loss.backward and optimizer.step once; print w and loss.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 8. Test a failure

Repeat a bounded number of epochs on synthetic data; inspect whether error decreases, without inventing a final model metric.

**Checkpoint:** Write the expected result before using the tool.

### 9. Preserve evidence

Evaluate on held-out invented x=4 with expected target 8; document difference and no claims of generalization.

**Checkpoint:** Identify which part could fail, and what evidence would distinguish outcomes.

### 10. Summarize for a novice

Save script, exact seed if used, runtime/CPU limitations, test outputs and safety note about no confidential training data.

**Checkpoint:** Mark actual operation PASS, FAIL or NOT RUN honestly.

### Reproducible practice code (where appropriate)

~~~python
import torch

x = torch.tensor([1., 2., 3.])
y = torch.tensor([2., 4., 6.])
w = torch.nn.Parameter(torch.tensor(0.0))
optimizer = torch.optim.SGD([w], lr=0.01)
for epoch in range(400):
    optimizer.zero_grad()
    loss = torch.mean((w * x - y)**2)
    loss.backward()
    optimizer.step()
print('learned weight:', float(w.detach()))
print('holdout prediction:', float((w.detach() * 4)))
~~~

Copy code only into an owned practice environment. The presence of code is not a substitute for actual runtime execution, current package compatibility checks or source/licence review.


## 7. Worked example and evidence

**Expected answer:** Ideal w=2 produces y=[2,4,6] exactly and predicts 8 for x=4. At w=0 the average squared error is (4+16+36)/3=18.6667. Actual optimizer convergence has NOT been measured.

| Check | Expected | Truthful evidence state |
| --- | --- | --- |
| Source/data permission | Synthetic data / authorized VM | PASS / FAIL / NOT RUN |
| Core method | Follows written algorithm | PASS / FAIL / SIMULATED |
| Result | Matches expected arithmetic/state | PASS / FAIL / NOT RUN |
| Failure/boundary | Handled without unsafe side effects | PASS / FAIL / NOT RUN |
| Version, resources and licences | Documented actual state | VERIFIED / NOT CHECKED |

A metric should say whether it came from a fabricated demonstration, actual model evaluation or manual arithmetic. A line of sample code is not a measurement.

## 8. Independent exercise and solution

**Do the task without copying:** Use x=[1,2,3], y=[3,6,9] with expected w=3. Compute initial MSE when w=0, then document an independent training procedure and holdout x=4 target.

**Expected independent answer:** Initial MSE=(9+36+81)/3=42. Ideal holdout y=12. Paper arithmetic does not prove actual PyTorch execution.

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

**Tool-specific limit:** Training with tiny synthetic points is only a lesson, not statistical evidence. Do not copy GPUs, model weights or data from sources without licences.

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

**Official guide:** https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html  
**Checklist:** [TODO](../TODO.md) · **Graph:** [Tutorial Graph](../tutorial%20graph.md).

**Release boundary:** Written module is authored; actual model training, cloud tracking, Remix compilation and novice testing have not been executed or verified by the author.

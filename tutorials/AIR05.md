# AIR05: Experiment Tracking, Registries, Deployment Monitoring, Rollback and Resource Budgets

**Module ID:** AIR05  
**Field / stage:** AIR · AI Research, Model Development and MLOps  
**Prerequisites:** [AIR04](AIR04.md), [AIA05](AIA05.md) and software deployment basics  
**Outcome:** Track an experiment, register a model version, define deployment monitoring and demonstrate a rollback decision using a CPU-friendly simulated release.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** MLflow or equivalent local tracking, spreadsheet fallback, model artifacts and synthetic monitoring data.  
**Safety/ethics:** Use local/sandbox environments. Do not deploy unvalidated models into high-impact production workflows.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> model_final_v7_reallyfinal.pkl is not a model registry. It is a cry for help.

## 1. Why this matters

MLOps keeps experiments and deployments traceable. Parameters, metrics, artifacts, data/code versions, model lineage, deployment signals and rollback criteria must survive beyond one notebook session.

## 2. Learning objectives

1. Track runs and artifacts.
2. Record code/data/model lineage.
3. Explain model registry/versioning.
4. Define deployment acceptance checks.
5. Monitor quality/latency/drift proxies.
6. Set resource budget and rollback triggers.

## 3. Core model

~~~mermaid
flowchart LR
    A[Question or model] --> B[Method and data]
    B --> C[Run experiment]
    C --> D[Measure evidence]
    D --> E[Compare and decide]
    E --> F[Document and monitor]
~~~

**Text alternative:** Begin with a question or model, choose the method and data, run the experiment, measure evidence, compare results, then document and monitor the decision.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Experiment run | One execution with parameters, metrics and artifacts. |
| Artifact | Produced file such as model, chart or evaluation report. |
| Registry | Managed record of model versions and metadata. |
| Lineage | Trace from data/code/run to model. |
| Drift | Change in input or relationship patterns over time. |
| Rollback | Return to a known acceptable model/version. |

## 5. Core ideas

### 1. Tracking

Log parameters, metrics, code/data reference and artifacts for every meaningful run.

### 2. Registry

Use versioned model records/aliases/tags rather than filenames alone.

### 3. Promotion

A registered model should pass defined checks before serving traffic.

### 4. Monitoring

Track system health plus task-specific quality proxies and human feedback.

### 5. Rollback

Define threshold and known-good version before failure occurs.

### 6. Resource budget

Record CPU/GPU time, memory, storage, latency and financial cost as experiment/deployment constraints.

## 6. Guided activity: track and promote a simulated model release

1. Create two experiment runs with different hyperparameters.
2. Log parameters, metrics and one artifact for each using MLflow or a spreadsheet equivalent.
3. Record dataset/code version.
4. Choose the better candidate using predefined criteria.
5. Register/label it as candidate.
6. Review supplied deployment metrics showing latency and quality regression.
7. Apply a rollback threshold.
8. Record rollback to the prior known-good version.
9. Write one resource-budget note.

### Expected evidence

A reviewer can trace the deployed/candidate model back to its experiment evidence and understand why rollback occurred.

## 7. Repeat with a changed condition

Simulate a second release where quality improves but inference cost doubles; decide whether to promote.

## 8. Independent task: mini MLOps release record

Create an experiment-to-release record for at least three runs, including candidate selection, monitoring and rollback criteria.

### Deliverables
- Run table/log.
- Artifacts.
- Lineage record.
- Model version/registry note.
- Acceptance criteria.
- Monitoring plan.
- Rollback rule.
- Resource budget.

## 9. Reproducibility and recovery flow

~~~mermaid
flowchart TD
    Run[Run experiment] --> Repro{Can another run reproduce it?}
    Repro -->|No| Trace[Check seed data code environment and config]
    Trace --> Fix[Fix documentation or source of nondeterminism]
    Fix --> Run
    Repro -->|Yes| Better{Improves relevant evidence?}
    Better -->|No| Reject[Reject or revise hypothesis]
    Better -->|Yes| Register[Record model evidence limits and version]
~~~

**Text alternative:** After an experiment, check reproducibility. If it fails, inspect seed, data, code, environment and configuration. If it reproduces, compare relevant evidence and either reject/revise the hypothesis or record the improved model with its limitations.

## 10. Model answer / checking guidance

A strong workflow makes a model reproducible and reversible; it does not rely on remembering which notebook cell produced a file.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Only best run saved | Track comparisons. |
| Filename as version control | Use metadata/versioning. |
| No dataset/code lineage | Record references. |
| Monitoring only uptime | Include model/task quality. |
| Rollback invented during incident | Predefine. |

## 12. Accessibility and low-resource alternatives

Use spreadsheet/manual registry simulation if MLflow setup is impractical. The learning outcome is lifecycle traceability, not mastery of one product UI.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Experiment tracking | 5 |
| Lineage | 5 |
| Registry/versioning | 5 |
| Release criteria | 5 |
| Monitoring/rollback | 5 |
| Resource budget | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if deployed artifacts cannot be traced to evaluation evidence or if no known-good rollback path exists.

## 14. Quick review
1. What is an experiment run?
2. What is lineage?
3. What is a registry?
4. Why monitor more than uptime?
5. What is rollback?
6. Why track resources?

## 15. Current official references
- MLflow Tracking: https://mlflow.org/docs/latest/ml/tracking/
- MLflow Model Registry: https://mlflow.org/docs/latest/ml/model-registry/
- Hugging Face model cards: https://huggingface.co/docs/hub/model-cards

## 16. Next step

**Previous / related:** [AIR04: Evaluation, Ablations, Robustness and Fairness](AIR04.md)  
**Next:** [AIR-C: Reproducible Model Comparison Capstone](AIR-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, reproducibility/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
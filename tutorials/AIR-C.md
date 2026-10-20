# AIR-C: AI Research and MLOps Capstone — Reproduce a Modest Model Comparison

**Module ID:** AIR-C  
**Field:** AIR · AI Research, Model Development and MLOps  
**Prerequisites:** AIR01–AIR05, plus the mapped ML/mathematics/programming prerequisites  
**Assessment type:** Reproducible experiment package with model card  
**Estimated time:** 6–12 hours using CPU-friendly scope  
**Outcome:** Reproduce a modest baseline-versus-model comparison, publish evaluation, lineage, limitations and a model card, and demonstrate a rollback-ready release record  
**Tools:** Notebook/script, lawful small dataset, experiment tracker or structured log, optional MLflow/Hugging Face-style documentation  
**Safety:** Use lawful public/synthetic data. Avoid high-impact deployment. Never fabricate experiments, model results or provenance.  
**Status:** Complete written capstone specification; live replication and inter-rater validation remain pending  
**Reviewed:** 19 October 2026

> A reproducible experiment is one where another person can discover exactly how disappointing your result was, which is scientifically much more useful than an unreproducible miracle.

## 1. Capstone brief

Choose one modest task that can run on available hardware. Examples:

- small tabular classifier/regressor;
- lightweight text classifier;
- tiny image classifier using transfer learning;
- comparison of two embedding/retrieval settings;
- evaluation-only comparison using supplied model outputs.

Do not choose a scope requiring expensive training merely to look advanced.

## 2. Research question and baseline

State:

- research question;
- measurable hypothesis;
- primary metric and secondary metrics;
- baseline;
- candidate method;
- success/failure threshold;
- resource budget.

## 3. Dataset package

Provide:

- source and rights/provenance;
- data-cleaning steps;
- duplicate check;
- unit of independence;
- train/validation/test split;
- leakage check;
- class/distribution summary;
- dataset limitations.

## 4. Experiment flow

~~~mermaid
flowchart LR
    Question[Question and baseline] --> Data[Lawful curated dataset]
    Data --> Runs[Tracked experiment runs]
    Runs --> Eval[Fixed evaluation and ablations]
    Eval --> Select[Select or reject candidate]
    Select --> Card[Model card and lineage]
    Card --> Release[Simulated release monitor rollback]
~~~

**Text alternative:** Define the question and baseline, curate lawful data, track runs, evaluate with fixed tests and ablations, select or reject the candidate, publish a model card and lineage, then simulate release monitoring and rollback.

## 5. Minimum experiment evidence

Run or simulate at least:

- one baseline;
- two candidate configurations;
- one ablation;
- one robustness/slice check;
- one repeated run or seed check where relevant.

Record all planned results, not only the best one.

## 6. Evaluation

Include:

- primary/secondary metrics;
- error analysis;
- baseline comparison;
- uncertainty/sample-size caveats;
- robustness result;
- subgroup/slice result where ethically appropriate;
- resource use;
- conclusion relative to the original hypothesis.

## 7. Reproducibility package

~~~mermaid
flowchart TD
    Reproduce[Fresh rerun] --> Match{Result reasonably matches?}
    Match -->|No| Trace[Inspect code data environment seed config]
    Trace --> Fix[Fix package and rerun]
    Fix --> Reproduce
    Match -->|Yes| Register[Register candidate and evidence]
    Register --> Monitor[Simulate monitoring]
    Monitor --> Rollback{Rollback threshold crossed?}
    Rollback -->|Yes| Previous[Restore known-good version]
    Rollback -->|No| Keep[Keep candidate]
~~~

**Text alternative:** Rerun from a clean setup. If results do not reasonably match, inspect code, data, environment, seed and configuration, fix the package and rerun. Once reproducible, register the candidate, simulate monitoring and rollback if thresholds are crossed.

## 8. Model card

Document:

- model/task;
- intended uses;
- out-of-scope uses;
- training/fine-tuning data summary;
- evaluation data/metrics;
- limitations;
- bias/fairness observations;
- environmental/resource note;
- version/date;
- responsible contact/ownership where applicable.

## 9. MLOps evidence

Provide:

- run IDs or structured run log;
- parameter/metric artifacts;
- code/data versions;
- selected model version;
- promotion criteria;
- monitoring signals;
- rollback threshold and known-good version.

## 10. Required deliverables

- Research proposal
- Dataset card/provenance record
- Reproducible code/notebook or evaluation package
- Experiment tracking evidence
- Evaluation/ablation/robustness report
- Resource budget
- Model card
- Registry/release record
- Rollback simulation
- Reflection on unsupported claims and limitations

## 11. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Question, hypothesis and baseline | 10 |
| Dataset provenance and leakage control | 15 |
| Experiment design/tracking | 15 |
| Evaluation, ablation and robustness | 20 |
| Reproducibility | 15 |
| Model card and limitations | 10 |
| Registry, monitoring and rollback | 10 |
| Resource discipline | 5 |
| **Total** | **100** |

**Suggested mastery:** 75/100, at least 50% in every row, plus all critical conditions.

## 12. Critical conditions

Do not pass if the learner:

- fabricates results;
- hides failed runs to make the comparison look stronger;
- uses restricted/private data without authorization;
- allows known train/test leakage to stand;
- chooses metrics only after seeing the results;
- cannot trace the selected model to data/code/run evidence;
- claims broad fairness or safety from narrow tests;
- has no rollback-ready known-good version.

## 13. Current official references

- Hugging Face model cards: https://huggingface.co/docs/hub/model-cards
- MLflow Tracking: https://mlflow.org/docs/latest/ml/tracking/
- MLflow Model Registry: https://mlflow.org/docs/latest/ml/model-registry/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework

## 14. Completion

**Previous:** [AIR05: Experiment Tracking, Registries, Monitoring and Rollback](AIR05.md)  
**Next:** Domain research, advanced ML or production reliability work as appropriate  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written AI research/MLOps capstone with baseline comparison, lawful data, tracked experiments, reproducibility, model-card evidence, monitoring and rollback. Live replication validation remains pending.

## 15. Worked answer: a reproducible comparison without invented runs

**Illustrative calculation only:** Consider a tiny, labelled synthetic evaluation set of ten fictional examples. The baseline makes six correct predictions (6/10 = 60%) and a candidate makes seven correct predictions (7/10 = 70%). The observed difference *if those hypothetical counts actually occurred* would be 10 percentage points, not a verified lift in the real world.

A complete study would freeze the test set and metrics before comparison, record seed, data provenance, preprocessing, dependencies, training/run identifiers, latency or resource cost, and classify all invalid or missing predictions in advance. It would check for duplicates or shared individuals/records across training and test. Retain every failed run; cherry-picking only the seventh success is not acceptable.

**Model decision:** On ten examples the difference is too fragile to support deployment or broad fairness claims. The candidate remains experimental. A model card should say Intended use: classroom synthetic classification; Provenance: invented exercise; Performance: UNTESTED in real tools; Limitations: tiny sample, unknown generalization and subgroup behavior; Not intended for medical, financial or hiring decisions.

**Failure and rollback case:** The candidate's latency rises above a threshold chosen before testing. Expected response is to stop promotion and retain the known-good baseline artifact plus version manifest. Actual metric and rollback verification remain NOT RUN until a real controlled lab exists.

**Independent variation:** If the candidate correctly predicts five of ten cases while the baseline has six, the hypothetical difference is minus 10 percentage points; the learner should report deterioration plainly and investigate error patterns instead of rewriting the success threshold.

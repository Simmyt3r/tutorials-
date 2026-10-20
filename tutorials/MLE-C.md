# MLE-C: Capstone: Compare a Baseline and a Reproducible ML Classifier

**Module ID:** MLE-C  
**Track:** MLE Machine Learning · L4 capstone  
**Prerequisites:** [MLE01](MLE01.md), [MLE02](MLE02.md), [MLE03](MLE03.md), [MLE04](MLE04.md), [MLE05](MLE05.md)  
**Outcome:** Explain and evaluate a safe low-stakes model against a transparent baseline.  
**Time:** 8–14 hours  
**Access:** Paper calculations first; optional local Python/editor.  
**Status:** Authored Markdown; real ML experiment and novice classroom validation pending.  
**Safety:** Invented/publicly licensed datasets only; no real consequential decisions based on toy models.

## 1. The everyday analogy

A trained model learns patterns from examples the way a learner practises many labeled problems, but unlike an individual judgement a classifier can still fail systematically on unfamiliar cases. A good model exercise includes a baseline, independent test and error review.

## 2. Data/process diagram

~~~mermaid
flowchart LR
 A[Question and safe dataset]-->B[Train/validation/test]
 B-->C[Baseline and pipeline]
 C-->D[Model selection on validation]
 D-->E[One holdout evaluation]
 E-->F[Error, limits and reproducibility report]
~~~

**Text alternative:** Define permissible labels and features, separate training from final test, learn without leaked information, measure errors relative to baseline and explicitly withhold unsupported deployment claims.

## 3. Detailed guided lesson

1. State a low-stakes educational classification task: classify synthetic handout topics from non-sensitive numeric/example features. No personal or medical eligibility decision is allowed.
2. Define target, features, data dictionary, provenance and whether all inputs would be available at prediction time.
3. Prefer a public teaching dataset bundled with a stable ML library or fully invented practice records; list data license and any limitations. Never claim invented records represent students.
4. Write split plan for 100 hypothetical independent rows: 60 train, 20 validation, 20 test. Keep group/chronological constraints if actual data require them.
5. Define a DummyClassifier majority baseline; compare with a simple logistic regression or decision tree. Training and preprocessing must occur inside a pipeline fitted only on training.
6. Choose model/hyperparameters using validation or cross-validation restricted to non-test data; do not repeatedly peek at test for tuning.
7. Report separate classification metrics on held-out examples: accuracy, precision/recall for defined positive class and confusion matrix; show what each error means.
8. Include an illustrative confusion matrix TP=6 FP=2 FN=1 TN=11: accuracy 85%, precision 75%, recall ≈85.7%, F1 80%. Note synthetic arithmetic is not any actual model result.
9. For actual execution, record package version, random seed, split assignments, source code, output and runtime; write NOT RUN if no computer.
10. Conduct a one-row corrupted-input test, an unseen-category handling test, a duplicate-row/leakage audit, and a comparison against baseline with evidence.
11. Write short model card: purpose, not-for-use cases, dataset scope, known uncertainty, error risks, monitoring and rollback ownership.
12. Package README, input schema, runnable notebook or script if executed, model decision table, evaluation result, ethics note and a test checklist. A paper plan can earn method marks but not executed-model marks.

## 4. Guided practice with changed numbers

For the synthetic 20-case matrix verify TP+FP+FN+TN =20, accuracy=17/20=85%, F1=12/15=80%. Explain why no actual prediction results are implied.

## 5. Independent task

Build second low-risk classification exercise using a permitted offline sample dataset, choose a majority baseline and one simple estimator, and provide a reproducible evaluation table with actual/simulated status.

**Submission:** Dataset dictionary, calculation or runnable source as available, outcome table, leakage checks, independent exercise solution and observed versus simulated execution status.

## 6. Worked answer

Correct capstone separates train/val/test, preprocessing and lockbox test; numerical examples are consistent, model choice justified, and all unrun tasks honest.

## 7. Mistakes and recovery

Test used during tuning → stop/redo independent evaluation; undefined positive class → label; missing package → paper route; real student data added → remove; no baseline → add.

## 8. Understanding check and answers

Why baseline? Reference performance. When test evaluated? Once after design. Is 85% example a measured run? No. What is F1? Precision/recall harmonic measure. Does capstone certify deployment? No.

## 9. Mastery rubric

| Criterion | Points |
| --- | ---: |
| Appropriate problem/data provenance | 15 |
| Split and leakage control | 20 |
| Baseline and model method | 20 |
| Honest evaluation and error analysis | 20 |
| Responsibility, security and limitations | 15 |
| Reproducibility and test evidence | 10 |
| **Total** | **100** |

**Suggested pass:** 80/100. The course does not certify a deployed decision-making system.

## 10. Offline and inclusive alternative

Use 10–20 invented rows, printed columns and a calculator; draw the confusion matrix and explain labels in words. An offline simulation shows conceptual competence, not execution of a training library.

## 11. Next lesson and official documentation

**Next:** [MLE-T01](MLE-T01.md)  
**Tutorial Graph:** [Graph](../tutorial%20graph.md)  
**Further reading:** https://scikit-learn.org/stable/common_pitfalls

**Validation status:** Numeric toy examples checked in writing. No real model training or independent test-set outcome is claimed by these Markdown lessons.

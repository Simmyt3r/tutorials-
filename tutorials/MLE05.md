# MLE05: Model Deployment, Drift, Privacy and Responsible Monitoring

**Module ID:** MLE05  
**Track:** MLE Machine Learning · L4  
**Prerequisites:** [MLE04](MLE04.md), [DEV04](DEV04.md)  
**Outcome:** Explain and evaluate a safe low-stakes model against a transparent baseline.  
**Time:** 3–5 hours  
**Access:** Paper calculations first; optional local Python/editor.  
**Status:** Authored Markdown; real ML experiment and novice classroom validation pending.  
**Safety:** Invented/publicly licensed datasets only; no real consequential decisions based on toy models.

## 1. The everyday analogy

A trained model learns patterns from examples the way a learner practises many labeled problems, but unlike an individual judgement a classifier can still fail systematically on unfamiliar cases. A good model exercise includes a baseline, independent test and error review.

## 2. Data/process diagram

~~~mermaid
flowchart TD
 A[Review model scope]-->B[Validate inputs/permissions]
 B-->C[Shadow or controlled trial]
 C-->D[Monitor errors and drift]
 D-->E{Quality gate pass?}
 E-->|No|F[Rollback and review]
 E-->|Yes|G[Continue with oversight]
~~~

**Text alternative:** Define permissible labels and features, separate training from final test, learn without leaked information, measure errors relative to baseline and explicitly withhold unsupported deployment claims.

## 3. Detailed guided lesson

1. Treat the invented handout classifier as an **assistive suggestion**, never a gate preventing a learner from accessing materials or receiving important services.
2. Define a model card: purpose, expected input schema, training source, reference baseline, relevant groups, known limits and explicit prohibited use.
3. Draw a safe input API contract: pages integer 1–200, topic one of declared values plus unknown handling, no student national identity or actual private documents.
4. Define pre-deployment gates: untouched evaluation, accuracy and minority error metrics, input validation, version pin, rollback path, accessibility and responsible owner sign-off.
5. Separate a shadow test (model predictions logged for evaluation, **not used** to decide outcomes) from a production decision.
6. Explain data drift versus concept drift: feature distribution changes versus relationship between inputs and outcome changing. Neither is proven from one surprising row.
7. For fictitious monitoring, predict 100 examples weekly and later observe ground truth for only 40. Accuracy cannot be truthfully calculated over all 100 if outcomes for 60 are still unknown.
8. Record metric slices with appropriate safeguards; very small cohorts should not be exposed or overinterpreted. Avoid storing unnecessary personal data for "monitoring".
9. Create incident playbook: out-of-range input → reject; repeated wrong recommendations → disable/roll back after review; unexpected data leak → incident response and evidence preservation.
10. Plan retraining only after checking data licensing, fairness, independent evaluation and serving compatibility. Automatic retraining on unverified user feedback is risky.

## 4. Guided practice with changed numbers

A model was correct for 30 of the 40 predictions with verified outcomes. Calculated observed subset accuracy=75%, not 30%. Explain selection bias when labels are missing for 60.

## 5. Independent task

Write deployment checklist for invented book-recommendation classifier, including permissions, one monitoring metric, drift indicator, rollback decision and privacy/data minimization.

**Submission:** Dataset dictionary, calculation or runnable source as available, outcome table, leakage checks, independent exercise solution and observed versus simulated execution status.

## 6. Worked answer

30/40=75% on known outcomes only. A safe model has ownership, scope and rollback; cannot claim perfect generalization or privacy from documentation alone.

## 7. Mistakes and recovery

All requests labelled correct despite missing truth → fix denominator; sensitive logs → minimize; no rollback → add; drift called causal → investigate.

## 8. Understanding check and answers

Shadow test makes decisions? No. What is drift? Distribution/relationship changes. 30/40? 75%. Is 30/100 valid accuracy? No. Why rollback? Safety.

## 9. Mastery rubric

| Criterion | Points |
| --- | ---: |
| Concepts and data definition | 5 |
| Guided model/math example | 5 |
| Independent changed-data exercise | 5 |
| Correct metrics or answers | 5 |
| Error/leakage identification | 5 |
| Privacy, honesty and clear reporting | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30. The course does not certify a deployed decision-making system.

## 10. Offline and inclusive alternative

Use 10–20 invented rows, printed columns and a calculator; draw the confusion matrix and explain labels in words. An offline simulation shows conceptual competence, not execution of a training library.

## 11. Next lesson and official documentation

**Next:** [MLE-C](MLE-C.md)  
**Tutorial Graph:** [Graph](../tutorial%20graph.md)  
**Further reading:** https://scikit-learn.org/stable/common_pitfalls

**Validation status:** Numeric toy examples checked in writing. No real model training or independent test-set outcome is claimed by these Markdown lessons.

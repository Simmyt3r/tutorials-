# MLE04: Supervised Versus Unsupervised Models and Error Analysis

**Module ID:** MLE04  
**Track:** MLE Machine Learning · L4  
**Prerequisites:** [MLE03](MLE03.md), [DSC04](DSC04.md)  
**Outcome:** Explain and evaluate a safe low-stakes model against a transparent baseline.  
**Time:** 3–5 hours  
**Access:** Paper calculations first; optional local Python/editor.  
**Status:** Authored Markdown; real ML experiment and novice classroom validation pending.  
**Safety:** Invented/publicly licensed datasets only; no real consequential decisions based on toy models.

## 1. The everyday analogy

A trained model learns patterns from examples the way a learner practises many labeled problems, but unlike an individual judgement a classifier can still fail systematically on unfamiliar cases. A good model exercise includes a baseline, independent test and error review.

## 2. Data/process diagram

~~~mermaid
flowchart LR
 A[Define task and target]-->B{Labelled outcomes?}
 B-->|Yes|C[Supervised classification/regression]
 B-->|No|D[Exploratory clustering]
 C-->E[Inspect errors and baseline]
 D-->E
 E-->F[Discuss uncertainty and limits]
~~~

**Text alternative:** Define permissible labels and features, separate training from final test, learn without leaked information, measure errors relative to baseline and explicitly withhold unsupported deployment claims.

## 3. Detailed guided lesson

1. Choose fictional question whether a practice handout is long/short, based on labelled examples. Classification uses categorical target; regression predicts a numeric value such as expected minutes to read.
2. For supervised comparison, make a toy data table of 12 fictional items with known category and a simple rule baseline. Evaluate on held-out items where possible, not just training.
3. Explain training a decision tree by choosing thresholds and logistic regression as a model of outcome probabilities. Do not equate probability 0.8 with guaranteed outcome.
4. For an **unlabelled** dataset, demonstrate conceptual clustering: hypothetical [2,3,4,12,13,14] pages can form two natural groups, but there is no pre-existing truth that one cluster is good or bad.
5. Explain that assigning group names after clustering is interpretation, not independently validated causal labels.
6. Draw a simple error table for supervised predictions: actual yes, predicted no (false negative); actual no, predicted yes (false positive); describe different impacts and recovery.
7. For segmentation, warn that clusters built from purchase behavior or demographics can create inequitable treatment. Use only non-sensitive invented classroom attributes.
8. Explore outliers: a 100-page report compared with 1–10-page examples may be an unusual but valid document; blindly deleting it changes data definition.
9. Produce model-choice worksheet: question, label availability, baseline, training/evaluation method, error types, limitations and human review.

## 4. Guided practice with changed numbers

Imagine grouping [1,2,3,20,21,22] without labels. Can you call the second cluster 'unmotivated students'? No; the numbers do not justify that label.

## 5. Independent task

Choose an educational inventory classification task and an unsupervised clustering task, explaining expected outcomes, two failure types, and why clusters are not causes.

**Submission:** Dataset dictionary, calculation or runnable source as available, outcome table, leakage checks, independent exercise solution and observed versus simulated execution status.

## 6. Worked answer

Supervised requires labels, unsupervised may discover structure; neither justifies moral assessments of people from a group number.

## 7. Mistakes and recovery

Cluster interpreted as ground truth → qualify; incorrect metric for regression → choose suitable error metric; outlier auto-deleted → inspect; model probability called certainty → explain.

## 8. Understanding check and answers

Classification target type? Category. Regression? Number. Clustering requires labels? No. Do clusters establish causes? No. Why examine FP/FN? Distinct harms.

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

**Next:** [MLE05](MLE05.md)  
**Tutorial Graph:** [Graph](../tutorial%20graph.md)  
**Further reading:** https://scikit-learn.org/stable/unsupervised_learning.html

**Validation status:** Numeric toy examples checked in writing. No real model training or independent test-set outcome is claimed by these Markdown lessons.

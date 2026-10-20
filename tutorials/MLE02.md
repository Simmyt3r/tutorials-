# MLE02: Train, Validation, Test, Leakage, Baselines and Classification Metrics

**Module ID:** MLE02  
**Track:** MLE Machine Learning · L4  
**Prerequisites:** [MLE01](MLE01.md), [DSC03](DSC03.md)  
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
 A[Data and target definition]-->B[Hold out test]
 B-->C[Train and validation]
 C-->D[Choose model without test peeking]
 D-->E[One locked test evaluation]
 E-->F[Report errors and metrics]
~~~

**Text alternative:** Define permissible labels and features, separate training from final test, learn without leaked information, measure errors relative to baseline and explicitly withhold unsupported deployment claims.

## 3. Detailed guided lesson

1. Invent 100 independent, appropriately collected examples. Propose split train=60, validation=20, test=20, preserving grouping/time constraints if repeated users or sequential data exist.
2. Training data fits model parameters. Validation compares candidate choices. Held-out test estimates generalization only after model/pipeline decisions are locked. Repeated test tuning contaminates test independence.
3. Define a toy confusion matrix for 20 cases: true positive TP=6, false positive FP=2, false negative FN=1, true negative TN=11. Check sum=20.
4. Accuracy=(TP+TN)/20=(6+11)/20=17/20=85%. Precision=TP/(TP+FP)=6/8=75%; recall=TP/(TP+FN)=6/7≈85.7%; specificity=TN/(TN+FP)=11/13≈84.6%.
5. F1=2TP/(2TP+FP+FN)=12/(12+2+1)=12/15=80%. Explain which errors matter given consequences; 85% accuracy is not enough information.
6. Make majority-class baseline for a hypothetical test with 15 negatives and 5 positives: always negative accuracy=15/20=75%, recall for positives=0. A seemingly decent accuracy can hide missing all rare positives.
7. Demonstrate leakage: computing feature normalization statistics on all 100 examples before separating test can reveal information from test distribution. Split first, fit preprocessing on training only.
8. A random split may be invalid where related examples share individuals, devices or future timestamps. Choose group/time split when appropriate and explain why.
9. Build evaluation report listing class definitions, intended application, split method, baseline, confusion matrix, error costs, uncertainty and untouched test status.

## 4. Guided practice with changed numbers

New toy TP=4 FP=1 FN=2 TN=13: calculate accuracy=17/20=85% again, precision=4/5=80%, recall=4/6≈66.7%. Explain why identical accuracy masks changed minority performance.

## 5. Independent task

Design train/val/test split for 120 labelled fictional cases using 72/24/24 and a 20-case confusion matrix, then calculate precision, recall and F1 with explicit target.

**Submission:** Dataset dictionary, calculation or runnable source as available, outcome table, leakage checks, independent exercise solution and observed versus simulated execution status.

## 6. Worked answer

Toy confusion matrix totals 20, accuracy 85%, precision 75%, recall ≈85.7%, F1=80%; grouping and leakage boundaries are essential.

## 7. Mistakes and recovery

Test tuned many times → rebuild independent holdout; positive definition unknown → state it; zero denominator in precision → handle/report undefined; split similar grouped items → group-aware evaluation.

## 8. Understanding check and answers

TP+FP+FN+TN? 20. Accuracy? 85%. Precision? 75%. Recall? 85.7%. Does best test score justify unlimited tuning? No.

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

**Next:** [MLE03](MLE03.md)  
**Tutorial Graph:** [Graph](../tutorial%20graph.md)  
**Further reading:** https://scikit-learn.org/stable/common_pitfalls

**Validation status:** Numeric toy examples checked in writing. No real model training or independent test-set outcome is claimed by these Markdown lessons.

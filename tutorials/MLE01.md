# MLE01: Learning from Examples: Features, Targets and Baselines

**Module ID:** MLE01  
**Track:** MLE Machine Learning · L4  
**Prerequisites:** [DSC02](DSC02.md), [DSC03](DSC03.md)  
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
 A[Define real question]-->B[Invent labelled examples]
 B-->C[Choose features and target]
 C-->D[Compare simple baseline]
 D-->E[Train a small learner]
 E-->F[Inspect errors]
~~~

**Text alternative:** Define permissible labels and features, separate training from final test, learn without leaked information, measure errors relative to baseline and explicitly withhold unsupported deployment claims.

## 3. Detailed guided lesson

1. Think of a fictional club wanting to identify whether a practice handout will be downloaded. Do not use real student identities, grades or behavioural logs.
2. Define target y as whether the sample handout is selected (yes/no), and features X as document length and topic. A target is the outcome to predict, not the same as an ID.
3. Make a six-row synthetic table with columns example_id, pages, topic, selected: A 2 Files yes; B 1 Typing yes; C 10 Coding no; D 12 Coding no; E 2 Typing yes; F 8 Files no.
4. Count positive labels 3/6, negative 3/6. The majority-class dummy predictor is tied; predicting one class everywhere gives accuracy 3/6=50% on these six examples. Fitting/testing on the same six rows would not establish generalization.
5. Write a hand rule: predict yes if pages<=2. For the fabricated six rows it matches all six labels, but that is a **perfect training fit**, not trustworthy future accuracy.
6. Differentiate supervised learning (examples with outcomes) from unsupervised grouping (features without target labels) and fixed rules authored by people.
7. Identify leakage: a column named download_confirmed_at created after selecting the document cannot be used to predict a decision in advance.
8. Explain uncertainty and harm: model predictions can be wrong; don't automatically deny learning access or label a student from an exercise score.
9. Document sample origin, target definition, feature availability time, naive baseline, observed calculation and what future separate test would be needed.

## 4. Guided practice with changed numbers

Predict all yes on a new synthetic batch of 8 where 6 yes and 2 no: accuracy 6/8=75%. Why is this baseline necessary before using a complex classifier?

## 5. Independent task

Build a fictional 10-row inventory category predictor with a target and at least two permitted features, a majority baseline and one leakage example.

**Submission:** Dataset dictionary, calculation or runnable source as available, outcome table, leakage checks, independent exercise solution and observed versus simulated execution status.

## 6. Worked answer

A sensible baseline and honest data definition precede model choice. Perfect fit on a few training rows is not proof of field reliability.

## 7. Mistakes and recovery

Target included as feature → remove; data includes real people → replace with synthetic; training accuracy called test result → correct; deployment from six examples → stop.

## 8. Understanding check and answers

What is feature? Input characteristic. Target? Predicted outcome. Six labels 3/3 dummy accuracy? 50% in sample. Is training perfection proof? No. Future-derived field allowed? No.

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

**Next:** [MLE02](MLE02.md)  
**Tutorial Graph:** [Graph](../tutorial%20graph.md)  
**Further reading:** https://scikit-learn.org/stable/supervised_learning.html

**Validation status:** Numeric toy examples checked in writing. No real model training or independent test-set outcome is claimed by these Markdown lessons.

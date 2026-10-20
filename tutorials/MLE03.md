# MLE03: Features, Missing Data, Encoding and Leakage-Safe Pipelines

**Module ID:** MLE03  
**Track:** MLE Machine Learning · L4  
**Prerequisites:** [MLE02](MLE02.md), [DSC02](DSC02.md)  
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
 A[Define available raw inputs]-->B[Split before fitting transforms]
 B-->C[Fit imputer/encoder on train]
 C-->D[Train model in pipeline]
 D-->E[Transform validation/test consistently]
 E-->F[Inspect mismatch and unknowns]
~~~

**Text alternative:** Define permissible labels and features, separate training from final test, learn without leaked information, measure errors relative to baseline and explicitly withhold unsupported deployment claims.

## 3. Detailed guided lesson

1. Make invented handout dataset with fields pages, topic, file_type and selected yes/no. Use only fields known before selection; a downloaded_at column is after-outcome leakage.
2. Identify numeric pages and categorical topic/file_type. If pages missing, decide imputation in training only; the missingness itself may carry meaning and should be documented.
3. Explain a train-only median. Training pages [2,4,6] have median 4. If validation pages [100] is included first, global median becomes 5 (sorted 2,4,6,100), which exposes validation distribution to preprocessing.
4. One-hot encode categories from training. With known topics Files, Typing, Coding, a new unseen Robotics category may appear on test; encoder should handle unknowns according to declared policy.
5. Standardize numeric values using mean/std of **training** only. Do not fit scaler to test; fitted values must be reused to transform new inputs.
6. Draw pipeline: raw schema -> train-only imputer -> train-only encoding/scaling -> estimator -> predictions. In scikit-learn ColumnTransformer/Pipeline can hold stages together.
7. Check leakage from duplicates: if same document ID appears in train and test, split by relevant document group rather than treating identical rows as independent.
8. Record data dictionary, feature types, missingness counts, acceptable ranges, transformations fitted on train, expected input at inference and fallback if no value is available.
9. Discuss fairness: using sensitive attributes, proxies or accessibility-related data may cause harm; exclude unnecessary fields and review purpose/permissions.

## 4. Guided practice with changed numbers

Training pages [1,3,5] median 3. Test page 100 should be transformed using training statistics, not make new median 4 or other value.

## 5. Independent task

Build preprocessing plan for invented attendance dataset with 2 numeric, 2 categorical fields and one missing case. Specify fit/transform boundaries and unseen-category behavior.

**Submission:** Dataset dictionary, calculation or runnable source as available, outcome table, leakage checks, independent exercise solution and observed versus simulated execution status.

## 6. Worked answer

All learned preprocessing statistics and vocabulary arise from training data only; validation/test are transformed after fitted pipeline, never used to fit it.

## 7. Mistakes and recovery

Future column used → remove; global median first → leakage; unseen category causes error → define handling; inconsistent transform at serving → reuse pipeline.

## 8. Understanding check and answers

Training median [2,4,6]? 4. Could test values fit scaler? No. What is one-hot? Category indicator columns. Why pipeline? Consistency/leakage control. Unknown categories? Document policy.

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

**Next:** [MLE04](MLE04.md)  
**Tutorial Graph:** [Graph](../tutorial%20graph.md)  
**Further reading:** https://scikit-learn.org/stable/common_pitfalls

**Validation status:** Numeric toy examples checked in writing. No real model training or independent test-set outcome is claimed by these Markdown lessons.

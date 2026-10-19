# AIR03: Frameworks, Tensors, Training Loops and Fine-Tuning Fundamentals

**Module ID:** AIR03  
**Field / stage:** AIR · AI Research, Model Development and MLOps  
**Prerequisites:** [AIR02](AIR02.md), SDE02 and MAT02/MAT04 or equivalent programming/math preparation  
**Outcome:** Explain and run or simulate a small training loop, distinguish parameters from hyperparameters and describe fine-tuning without treating training loss as proof of useful generalization.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** CPU-friendly notebook or pseudocode; small synthetic dataset; PyTorch/TensorFlow/JAX-style concepts may be used without requiring one framework.  
**Safety/ethics:** Use small lawful datasets and resource limits. Do not train on private/restricted data or assume internet-scale compute.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A decreasing training loss is evidence that optimization occurred. It is not a character reference for the model.

## 1. Why this matters

Researchers need a conceptual model of tensors, batches, forward passes, loss, gradients, optimization and checkpoints before fine-tuning systems responsibly.

## 2. Learning objectives

1. Explain tensors and batches.
2. Trace a training loop.
3. Distinguish parameters/hyperparameters.
4. Explain loss and gradients conceptually.
5. Use validation separately from training.
6. Explain fine-tuning and checkpointing.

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
| Tensor | Multi-dimensional array used to represent data/model values. |
| Parameter | Learned value updated during training. |
| Hyperparameter | Chosen setting such as learning rate or batch size. |
| Loss | Training objective measuring mismatch under a defined function. |
| Gradient | Direction/amount of local loss change used by optimizers. |
| Fine-tuning | Continuing training of an existing model on a narrower dataset/task. |

## 5. Core ideas

### 1. Training loop

Load batch → forward pass → compute loss → gradients → update parameters → repeat.

### 2. Training versus validation

Validation checks generalization during development; do not optimize directly on the final test set.

### 3. Hyperparameters

Learning rate, batch size and epochs can strongly affect results and resource usage.

### 4. Overfitting

Training performance can improve while validation performance worsens.

### 5. Fine-tuning

Start from pretrained weights, document base model/license/data, then adapt carefully to the task.

### 6. Checkpoints

Save model and optimizer/config state so experiments can resume and results can be traced.

## 6. Guided activity: trace a tiny binary-classification training loop

1. Inspect a 20-row synthetic dataset.
2. Represent features/labels as tensors or table equivalents.
3. Choose a simple baseline model.
4. Write the loop in pseudocode.
5. Record training and validation loss across five supplied epochs.
6. Identify where validation begins to worsen.
7. Choose a checkpoint.
8. Explain which settings are parameters versus hyperparameters.
9. State one reason not to continue training indefinitely.

### Expected evidence

The learner can explain every step and identifies overfitting from validation evidence rather than training loss alone.

## 7. Repeat with a changed condition

Change learning rate or batch size in a simulated run and compare convergence behavior.

## 8. Independent task: small training experiment plan

Design or run a CPU-friendly experiment with a simple model and document loop, settings, validation and checkpoint decision.

### Deliverables
- Data/batch description.
- Training-loop pseudocode/code.
- Parameters/hyperparameters table.
- Loss/metric log.
- Checkpoint choice.
- Resource note.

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

A strong submission separates optimization evidence from generalization evidence and records enough configuration to reproduce the run.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Training loss only | Track validation. |
| Hyperparameter called learned parameter | Separate. |
| Test set used every epoch | Protect final test. |
| Checkpoint means model file only | Record config/environment too. |
| More epochs assumed better | Watch overfitting. |

## 12. Accessibility and low-resource alternatives

Use pseudocode and supplied logs if compute is limited. Charts need table/text equivalents.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Tensor/batch concepts | 5 |
| Training loop | 5 |
| Parameters/hyperparameters | 5 |
| Validation | 5 |
| Checkpointing | 5 |
| Independent experiment | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner reports training loss alone as model quality or tunes repeatedly on the final test set.

## 14. Quick review
1. What is a tensor?
2. What is a parameter?
3. What is a hyperparameter?
4. What is loss?
5. Why use validation?
6. What is fine-tuning?

## 15. Current official references
- PyTorch tutorials/documentation: https://pytorch.org/tutorials/
- Hugging Face model cards: https://huggingface.co/docs/hub/model-cards

## 16. Next step

**Previous / related:** [AIR02: Dataset Curation and Provenance](AIR02.md)  
**Next:** [AIR04: Evaluation, Ablations, Robustness, Fairness and Reproducibility](AIR04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, reproducibility/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
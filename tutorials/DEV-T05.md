# DEV-T05: Sentry and Python Logging: Diagnose a Dummy Exception Without Leaking Data

**ID:** DEV-T05  
**Track:** DevOps / Reliability · Individual software practical  
**Prerequisites:** [DEV04](DEV04.md), [SEC03](SEC03.md), [SDE-T02](SDE-T02.md)  
**Practical outcome:** Carry out or safely simulate the defined task in Python standard logging offline; optional authorized Sentry project, explain results, and independently check another example.  
**Estimated time:** 4–6 hours  
**Device/cost:** Use owned/approved device; no paid account mandatory for conceptual paper route. Vendor tools may have quotas or system requirements.  
**Stage:** Authored Markdown, technical and first-time-learner testing pending.  
**Actual tool version/date:** NOT RUN during authoring. Record versions only if independently verified.

## 1. Why this matters to a beginner

Toy program calculates a paper quote. Calling total(0) raises 'Quantity must be positive'; error type is logged without person names, card details or API secrets.

**We will produce:** total(3,40)=120. total(0,40) raises ValueError. A correctly redacted log may contain 'ValueError: invalid practice quantity' but no private input.

Doing a task is only useful if the learner can tell correct output from an attractive mistake. We start with a result known on paper and use the tool to inspect or reproduce it.

## 2. Observable achievements

1. Describe the task, intended audience and inputs in plain language.
2. Explain new terminology and point to each stage in the process.
3. Follow the illustrated workflow safely in a suitable account/device, or state why no live tool run occurred.
4. Calculate or inspect an expected result before opening software.
5. Repair an invalid test input and demonstrate an independent example.
6. Save clear, honest evidence rather than fabricating screenshots or logs.

**Required recovery reading:** [DEV04](DEV04.md), [SEC03](SEC03.md), [SDE-T02](SDE-T02.md).

## 3. Simple process diagram

~~~mermaid
flowchart LR
  A["Define controlled example"]
  B["Select permitted tool"]
  C["Prepare and validate input"]
  D["Perform guided checks"]
  E["Compare with known output"]
  F["Record limits and next task"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram described as text:** 1. Define controlled example; 2. Select permitted tool; 3. Prepare and validate input; 4. Perform guided checks; 5. Compare with known output; 6. Record limits and next task. These labels preserve the full learning route without needing to see arrows.

## 4. Vocabulary explained

| Word | Plain-language meaning | Small example |
| --- | --- | --- |
| Input | Material given to software | Toy numbers or fictional JSON |
| Output | Result we expect and verify | Correct calculated total |
| Version | Which actual software build ran | Observed package number, not guessed |
| Verification | Checking an answer against independent facts | Hand calculation or test |
| Failure mode | What breaks or becomes unsafe | Wrong type or denied access |
| Evidence | True record of an observed task | PASS/FAIL/NOT RUN |
| Recovery | Restore safe state after mistake | Undo, stop, or rollback |

**Try it:** Explain to a partner why a passing test on fictional information does not certify a live company or healthcare system.

## 5. Tools, safe starting files and preparation

The named tool is **Python standard logging offline; optional authorized Sentry project**. Check its real documentation, OS/runtime support, local account rules, licence and data handling before use. The provided examples can be taught on paper or in a simple text editor if hardware or paid account access is unavailable. Label that fallback **SIMULATED**, never as an observed vendor product run.

**Special safety rule:** Exception traces can leak credentials, personal data and environment variables. Sentry is optional; verify privacy settings before sending any remote events.

Create a folder `practice-dev-t05`, separate from actual student, customer, patient or organizational data. Record any secret-bearing config externally and do not include it in a tutorial repo. Never perform a production deployment or migration based solely on a classroom diagram.

## 6. Guided practical: watch the first run and explain every step

**Expected example:** total(3,40)=120. total(0,40) raises ValueError. A correctly redacted log may contain 'ValueError: invalid practice quantity' but no private input.

### Step 1: Understand the outcome

Write input contract qty positive integer, price nonnegative integer. Work the valid quote qty3×price40=120 by hand.

**Checkpoint:** Write the task's exact success condition without relying on the app.

### Step 2: Prepare an owned workspace

Create isolated Python file with function total(qty,price) raising ValueError for qty<=0, and call inside try/except.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 3: Verify an input or condition

Configure built-in Python logging to log only exception type and a fixed safe message; do not log raw input from real users.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 4: Create the initial artifact

Run first with (3,40) and compare returned 120, then with (0,40) and inspect expected ValueError.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 5: Run or trace a small action

Explain what a stack trace contains and why exception messages or extra context can accidentally include secrets and PII.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 6: Inspect the result

Sketch error lifecycle: user action → validation error → logger → (optional) Sentry event → human triage → fix/test.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 7: Try a controlled error

Only for a company-approved Sentry test account, review current Python SDK docs, DSN handling, quota, sample rate and privacy scrubbing; never insert a real DSN in a lesson.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 8: Check limitations

Set a mock event fingerprint and release version 'practice-v1'. If actually using Sentry, generate only a synthetic error and record actual event ID without leaking private project URLs.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 9: Preserve evidence

Write failure/triage ticket with steps to reproduce, expected/actual, severity, owner, verified fix and follow-up test.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 10: Compare against truth

Change function to reject bool inputs, since bool subclasses int in Python. Test True as an invalid qty and explain why type checks matter.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 11: Close or document

Explain how to disable/close test reporting and preserve only anonymized training screenshots; do not claim actual cloud issue was created.

**Checkpoint:** Record observed PASS/FAIL/NOT RUN, preserving actual versions only if seen.

### Inspectable sample code / data (copy only into an owned practice file)

~~~python
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def total(qty, price):
    if type(qty) is not int or type(price) is not int:
        raise TypeError('Invalid practice types')
    if qty <= 0 or price < 0:
        raise ValueError('Invalid practice quantity or price')
    return qty * price

for q in (3, 0):
    try:
        print(total(q, 40))
    except (TypeError, ValueError) as exc:
        logging.warning('%s: invalid practice input', type(exc).__name__)
~~~

The sample is educational. Its presence is not evidence that it runs in every version of the named software, or that the service was operated.


## 7. Guided practice, checks and answer key

**Worked answer:** total(3,40)=120. total(0,40) raises ValueError. A correctly redacted log may contain 'ValueError: invalid practice quantity' but no private input.

Make a worksheet:

| Question | What is expected? | What really happened? |
| --- | --- | --- |
| Was input fictional and authorized? | YES | PASS/FAIL/NOT RUN |
| Was named software executed? | Only if approved and observed | PASS/FAIL/NOT RUN |
| Did the output match expected calculation? | See worked result above | PASS/FAIL/SIMULATED |
| Was invalid input safely handled? | ERROR/DENIED, not fabricated success | PASS/FAIL/NOT RUN |
| Could another learner redo the calculation? | Documented steps and inputs | YES/NO |

**Independent verification habit:** Use another method, even a paper calculation or source specification, before claiming a platform is working.

## 8. Try a changed problem by yourself

**Independent task:** Create function that accepts qty1..20 only. Test qty=5 price=30, qty=21 and qty='five'; state output/error and what is safe to log.

**Model solution (review after attempting):** 5×30=150; qty21 out-of-range; string invalid type; record input category/error type, not raw private payload.

**Submission requirements:** Practice source file or paper equivalent; labelled diagram; expected output; actual output and software version if observed; at least one invalid case; answer to the independent task; and a plain-language limitations note.

## 9. Errors and recovery guide

| Problem | Why it happens | Fix |
| --- | --- | --- |
| Named product unavailable | Device, account or cost restriction | Use printed route and mark tool NOT RUN |
| Formula or data type wrong | Input does not meet specification | Identify faulty field and recalculate |
| Unexpected success display | UI does not validate whole workflow | Check test results and backend evidence independently |
| Missing or private data | Wrong source chosen | Stop and remove from training environment responsibly |
| Confusing UI or menu absent | Software version differs | Check up-to-date official version documentation |
| Task exposes service or private record | Access boundaries not reviewed | Stop activity and ask responsible owner |

**Do not do this:** Exception traces can leak credentials, personal data and environment variables. Sentry is optional; verify privacy settings before sending any remote events.

## 10. Knowledge checks (with answers)

1. **What is an input?** Values or documents supplied to a tool.
2. **Why use synthetic cases?** To rehearse without leaking people's information or claiming real outcomes.
3. **Does a successful demo prove production safety?** No; security, reliability and domain review remain separate.
4. **What does NOT RUN mean?** The action or product wasn't actually executed, regardless of a correct written solution.
5. **What proves transfer of the skill?** Solving changed-data input with an independent answer check.

## 11. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Explains goal and terms to a novice | 5 |
| Uses correct data, permissions and accessible diagram | 5 |
| Completes guided activity with checkpoints | 5 |
| Solves independent variation | 5 |
| Handles invalid input, safety and privacy | 5 |
| Shows reproducible evidence and clear notes | 5 |
| **Total** | **30** |

**Provisional mastery:** 24/30 on conceptual outcomes. Live tool competence cannot be awarded without observed software operation, and sensitive systems require qualified reviewer sign-off.

## 12. Accessibility, offline learning and community context

Offer large print and simple language, use captions for any actual teaching videos, and give every diagram an equivalent description. Let learners on shared Android devices practice arithmetic, process flow and a paper error table. Ask them to explain the result verbally before requiring a full keyboard task. Maintain consent and avoid treating a classroom example as a verified Nigerian university, public agency or patient dataset.

## 13. Official references and the next practice

**Official starting reference:** https://docs.sentry.io/platforms/python/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Status at authoring:** Written instructional content completed. Live tool runs, accessibility testing and novice trials are outstanding. Real hardware, cloud deployments, model performance and patient-safety claims have not been established.

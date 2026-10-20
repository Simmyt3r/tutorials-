# DEV-T03: Vercel: Preview a Static Demo and Plan a Safe Rollback

**ID:** DEV-T03  
**Track:** DevOps / Reliability · Individual software practical  
**Prerequisites:** [DEV03](DEV03.md), [DEV-T01](DEV-T01.md), [WEB-T01](WEB-T01.md)  
**Practical outcome:** Carry out or safely simulate the defined task in Vercel dashboard or CLI in a disposable project, explain results, and independently check another example.  
**Estimated time:** 4–6 hours  
**Device/cost:** Use owned/approved device; no paid account mandatory for conceptual paper route. Vendor tools may have quotas or system requirements.  
**Stage:** Authored Markdown, technical and first-time-learner testing pending.  
**Actual tool version/date:** NOT RUN during authoring. Record versions only if independently verified.

## 1. Why this matters to a beginner

A one-page site displays 'Practice printing information' and its version 'v1'. An approved preview change makes it v2; a rollback plan restores v1 if the new copy is wrong.

**We will produce:** Synthetic acceptance table: baseline v1 text correct; preview v2 text correct; deliberate typo rejected; rollback should restore v1 only after an approved test. None of these remote deployments is claimed to have occurred.

Doing a task is only useful if the learner can tell correct output from an attractive mistake. We start with a result known on paper and use the tool to inspect or reproduce it.

## 2. Observable achievements

1. Describe the task, intended audience and inputs in plain language.
2. Explain new terminology and point to each stage in the process.
3. Follow the illustrated workflow safely in a suitable account/device, or state why no live tool run occurred.
4. Calculate or inspect an expected result before opening software.
5. Repair an invalid test input and demonstrate an independent example.
6. Save clear, honest evidence rather than fabricating screenshots or logs.

**Required recovery reading:** [DEV03](DEV03.md), [DEV-T01](DEV-T01.md), [WEB-T01](WEB-T01.md).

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

The named tool is **Vercel dashboard or CLI in a disposable project**. Check its real documentation, OS/runtime support, local account rules, licence and data handling before use. The provided examples can be taught on paper or in a simple text editor if hardware or paid account access is unavailable. Label that fallback **SIMULATED**, never as an observed vendor product run.

**Special safety rule:** Publishing exposes information. Never deploy company/private projects or promote or roll back a real service without project owner approval and a verified recovery path.

Create a folder `practice-dev-t03`, separate from actual student, customer, patient or organizational data. Record any secret-bearing config externally and do not include it in a tutorial repo. Never perform a production deployment or migration based solely on a classroom diagram.

## 6. Guided practical: watch the first run and explain every step

**Expected example:** Synthetic acceptance table: baseline v1 text correct; preview v2 text correct; deliberate typo rejected; rollback should restore v1 only after an approved test. None of these remote deployments is claimed to have occurred.

### Step 1: Understand the outcome

Write a deployment checklist defining owner, expected page text, safe repository, release criteria and a reversible failure.

**Checkpoint:** Write the task's exact success condition without relying on the app.

### Step 2: Prepare an owned workspace

Create a separate owned folder containing minimal static index.html with a heading, clear fictional label and version v1. Verify local browser renders exactly that.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 3: Verify an input or condition

Explain Preview versus Production and that a Git push/branch is not automatic authorization to publish publicly.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 4: Create the initial artifact

Check Vercel login, team/project scope, pricing/quotas and deployment protection for the actual account. Use only a newly created practice project.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 5: Run or trace a small action

Review Vercel's official Git or CLI deployment guide. If approved, link only the sandbox project and exclude .env, keys and real organizational data.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 6: Inspect the result

Create a first preview deployment and record its URL only if actually returned. Verify heading, mobile display and keyboard navigation.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 7: Try a controlled error

Change version string v1→v2 in the sandbox and deploy a new preview; compare outputs, inspect build logs and document a deliberate visible typo test.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 8: Check limitations

Create a release gate with required verification, reviewer and sign-off. Production promotion is OPTIONAL and must not be done without the owner approving public visibility.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 9: Preserve evidence

Write rollback drill plan with exact prior deployment ID or URL from actual account and the documented Vercel rollback or promotion workflow. Do not invent URLs or trigger rollback of a real project.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 10: Compare against truth

Test rollback only in the disposable project with explicit approval and confirm restored page reads v1; otherwise mark operation NOT RUN.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 11: Close or document

Document response headers, successful/failed checks, accessibility, file paths, owner, change record, current pricing restrictions and a no-public-deployment alternative.

**Checkpoint:** Record observed PASS/FAIL/NOT RUN, preserving actual versions only if seen.

### Inspectable sample code / data (copy only into an owned practice file)

~~~html
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Training Page</title></head><body><main><h1>Practice printing information</h1><p>Fictional tutorial demonstration, v1</p></main></body></html>
~~~

The sample is educational. Its presence is not evidence that it runs in every version of the named software, or that the service was operated.


## 7. Guided practice, checks and answer key

**Worked answer:** Synthetic acceptance table: baseline v1 text correct; preview v2 text correct; deliberate typo rejected; rollback should restore v1 only after an approved test. None of these remote deployments is claimed to have occurred.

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

**Independent task:** Design safe preview plan for fictional 'Campus Study Guide' static page versions A, B and faulty C. Specify five checks and how to identify which previously working release to restore.

**Model solution (review after attempting):** A and B verified under criteria, C blocked if faulty; restore by known deployment reference (not guessed URL). Confirm correct content and authorization after restore.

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

**Do not do this:** Publishing exposes information. Never deploy company/private projects or promote or roll back a real service without project owner approval and a verified recovery path.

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

**Official starting reference:** https://vercel.com/docs/projects/deploy-from-cli  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Status at authoring:** Written instructional content completed. Live tool runs, accessibility testing and novice trials are outstanding. Real hardware, cloud deployments, model performance and patient-safety claims have not been established.

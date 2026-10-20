# HLT-T02: Local FHIR Mock API: Demonstrate Consent-Aware Access Using Fake Records

**ID:** HLT-T02  
**Track:** Health Informatics · Individual software practical  
**Prerequisites:** [HLT-T01](HLT-T01.md), [HLT03](HLT03.md), [SEC02](SEC02.md)  
**Practical outcome:** Carry out or safely simulate the defined task in Local Python standard-library HTTP mock API, optional instructor-owned FHIR sandbox, explain results, and independently check another example.  
**Estimated time:** 4–6 hours  
**Device/cost:** Use owned/approved device; no paid account mandatory for conceptual paper route. Vendor tools may have quotas or system requirements.  
**Stage:** Authored Markdown, technical and first-time-learner testing pending.  
**Actual tool version/date:** NOT RUN during authoring. Record versions only if independently verified.

## 1. Why this matters to a beginner

A fake Patient/fictional-001 resource can be read only when practice requester has explicit 'read' permission. A denied request must not return patient content.

**We will produce:** Toy access matrix: approved/read→200 (fictional data only); guest/read→403; approved/write→403; unknown person/read→403. This is an educational policy simulation.

Doing a task is only useful if the learner can tell correct output from an attractive mistake. We start with a result known on paper and use the tool to inspect or reproduce it.

## 2. Observable achievements

1. Describe the task, intended audience and inputs in plain language.
2. Explain new terminology and point to each stage in the process.
3. Follow the illustrated workflow safely in a suitable account/device, or state why no live tool run occurred.
4. Calculate or inspect an expected result before opening software.
5. Repair an invalid test input and demonstrate an independent example.
6. Save clear, honest evidence rather than fabricating screenshots or logs.

**Required recovery reading:** [HLT-T01](HLT-T01.md), [HLT03](HLT03.md), [SEC02](SEC02.md).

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

The named tool is **Local Python standard-library HTTP mock API, optional instructor-owned FHIR sandbox**. Check its real documentation, OS/runtime support, local account rules, licence and data handling before use. The provided examples can be taught on paper or in a simple text editor if hardware or paid account access is unavailable. Label that fallback **SIMULATED**, never as an observed vendor product run.

**Special safety rule:** Never build or expose a real patient API based on string role toggles. Health exchange requires rigorously verified identities, consent, security and professional governance.

Create a folder `practice-hlt-t02`, separate from actual student, customer, patient or organizational data. Record any secret-bearing config externally and do not include it in a tutorial repo. Never perform a production deployment or migration based solely on a classroom diagram.

## 6. Guided practical: watch the first run and explain every step

**Expected example:** Toy access matrix: approved/read→200 (fictional data only); guest/read→403; approved/write→403; unknown person/read→403. This is an educational policy simulation.

### Step 1: Understand the outcome

Draw mock user→authorization check→local FHIR-like JSON response; note this is NOT a conformant FHIR server.

**Checkpoint:** Write the task's exact success condition without relying on the app.

### Step 2: Prepare an owned workspace

Create invented record with identifier synthetic-001 and no real patient identity; keep file in owned localhost project.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 3: Verify an input or condition

Write basic authorization matrix: approved role can read synthetic training record; anonymous/unknown role denied; write operation denied for everyone.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 4: Create the initial artifact

Design local function get_patient(requester_role) returning permitted dummy object or 403-like denied status. No network access required to learn policy.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 5: Run or trace a small action

Explain authentication confirms identity while authorization checks allowed action. A query parameter saying 'admin' is not a secure substitute for identity verification.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 6: Inspect the result

For optional HTTP demonstration, use a framework or local server on 127.0.0.1 only, with instructor-controlled mocked sessions and no open LAN/public port.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 7: Try a controlled error

Run approval test for role='approved' expecting 200 and record resourceType Patient; denial test for 'guest' expecting 403 and no body content.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 8: Check limitations

Repeat denied case for unknown identifier and missing permission; log only fictitious role/result/time, never clinical payload.

**Checkpoint:** Predict the state expected at this point and explain why.

### Step 9: Preserve evidence

Explain what a real FHIR REST API additionally needs: TLS, access tokens, scopes, audit trail, consent policy, version/profile validation and emergency access review.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 10: Compare against truth

Write high-level emergency access workflow for a hypothetical professional, requiring verified institution, justification, time limit, post-hoc review and revocation.

**Checkpoint:** Compare the step against the independent expected result before continuing.

### Step 11: Close or document

Submit safe function source or paper decision table, four test cases and note that no clinical interoperability/safety/authorization was independently verified.

**Checkpoint:** Record observed PASS/FAIL/NOT RUN, preserving actual versions only if seen.

### Inspectable sample code / data (copy only into an owned practice file)

~~~python
def get_patient(role, action='read'):
    if role != 'approved' or action != 'read':
        return 403, None
    return 200, {'resourceType':'Patient','id':'synthetic-001'}

assert get_patient('approved')[0] == 200
assert get_patient('guest')[0] == 403
~~~

The sample is educational. Its presence is not evidence that it runs in every version of the named software, or that the service was operated.


## 7. Guided practice, checks and answer key

**Worked answer:** Toy access matrix: approved/read→200 (fictional data only); guest/read→403; approved/write→403; unknown person/read→403. This is an educational policy simulation.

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

**Independent task:** Define fake AllergyIntolerance record, read permission assigned only to 'clinician_demo'. Show expected responses for clinician_demo, clerk_demo and anonymous; no real records.

**Model solution (review after attempting):** clinician_demo/read accepted under invented policy; clerk_demo/read and anonymous/read denied. Claims of legal clinical compliance remain NOT VERIFIED.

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

**Do not do this:** Never build or expose a real patient API based on string role toggles. Health exchange requires rigorously verified identities, consent, security and professional governance.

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

**Official starting reference:** https://hl7.org/fhir/R4/http.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Status at authoring:** Written instructional content completed. Live tool runs, accessibility testing and novice trials are outstanding. Real hardware, cloud deployments, model performance and patient-safety claims have not been established.

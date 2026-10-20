# AIA-T18: LangGraph: Create Explicit Workflow States and Human Approval

**Module ID:** AIA-T18  
**Specialization:** Applied AI · named-tool practical  
**Prerequisites:** [AIA-T17](AIA-T17.md)  
**Observable objective:** Safely demonstrate a small task in LangGraph state workflow; standalone Python state-machine alternative and independently verify its output.  
**Duration:** 4–6 hours including independent variation  
**Platform:** LangGraph state workflow; standalone Python state-machine alternative; see current official documentation for supported versions and licence.  
**Offline and budget route:** Paper or local Python scripts where applicable; do not claim named framework use if only paper is completed.  
**Authorship status:** Fully written Markdown lesson; **actual named software and novice review NOT RUN** during writing.

## 1. Begin with a familiar example

A mock print request copies=2 price=₦40 produces ₦80 but may not enter APPROVED until a real designated reviewer supplies a decision.

**Expected end product:** REQ01 progresses RECEIVED→VALIDATED→WAITING_APPROVAL; with explicit fictional reviewer decision 'reject', final REJECTED. No automatic approval exists and no printout occurs.

A system that returns an answer is not automatically a reliable or authorized system. Our learner must know where inputs come from, how to test them and who approves any meaningful action.

## 2. Learning outcomes

You should be able to:
1. Identify exactly one tool, its purpose, prerequisites and supported environment.
2. Build a controlled practice input with a known expected result.
3. Follow small steps, retaining errors instead of hiding them.
4. Explain a simple diagram and independent validation check.
5. Rework the same task on changed fictional input and document limitations.

**Prerequisite refresh:** [AIA-T17](AIA-T17.md).

## 3. Process and diagram

~~~mermaid
flowchart LR
  A["State fictional requirement"]
  B["Check permission and version"]
  C["Prepare bounded input"]
  D["Run/trace the tool"]
  E["Verify labels or calculations"]
  F["Review risks and evidence"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text equivalent:** 1. State fictional requirement; 2. Check permission and version; 3. Prepare bounded input; 4. Run/trace the tool; 5. Verify labels or calculations; 6. Review risks and evidence. The control route should be readable in print even when Mermaid is not rendered.

## 4. New words in plain English

| Term | Explanation | In this lab |
| --- | --- | --- |
| Dataset | Collection of practice records | Small fictional sentences/requests |
| Label | Expected correct category or result | REQUEST vs FEEDBACK |
| Baseline | Simple method to compare against | Paper lookup or calculator |
| Version | Specific software release | Actual installed package, if used |
| Validation | Checking rules on inputs and results | Reject bad type or unsupported claim |
| Trace | Steps of processing retained in order | Input → node → checked output |
| Evidence | Factually observed behaviour | PASS/FAIL/NOT RUN, not a guessed screenshot |

## 5. Prepare the tool and expected evidence

Use **LangGraph state workflow; standalone Python state-machine alternative** only in an owned/approved environment. Before installation, check actual OS/CPU/RAM, library compatibility, licences and any downloaded model weights. Create `practice-aia-t18` with dummy inputs and write what you expect **before** you execute anything.

If the software cannot be installed, do the same calculations and tracing on paper but clearly distinguish **conceptual competence** from **named tool proficiency**. Do not use student work, identifiable files, API keys or confidential data in a hosted experiment.

## 6. Guided task: follow and check each action

### Step 1. Define

Name states RECEIVED, VALIDATED, WAITING_APPROVAL, APPROVED, REJECTED and ERROR before writing any library code.

**Checkpoint:** Label every practice record synthetic.

### Step 2. Prepare

Create synthetic request {id:REQ01,copies:2,price:40}; reject non-integer, zero or negative copies.

**Checkpoint:** Note the expected state before moving on.

### Step 3. Check

Draw transition arrows with conditions and ensure both rejection and error are terminal and recorded.

**Checkpoint:** State how this operation can be checked independently.

### Step 4. Configure

Read the current LangGraph StateGraph/checkpointer and human-interrupt documentation; avoid assuming a named API remains stable across releases.

**Checkpoint:** Note the expected state before moving on.

### Step 5. Run

If package/environment permit, implement typed state containing request, proposed_total, reviewer_decision and history. Otherwise use explicit plain Python transition function.

**Checkpoint:** State how this operation can be checked independently.

### Step 6. Verify

Calculate proposed_total=80 using deterministic multiplication, then enter WAITING_APPROVAL rather than automatically doing the next action.

**Checkpoint:** Note the expected state before moving on.

### Step 7. Inspect

Add a reviewer decision gate that records human identity/role only with authorization; never fabricate a live approval.

**Checkpoint:** State how this operation can be checked independently.

### Step 8. Review

On reject or timeout, output REJECTED or WAITING_APPROVAL, not APPROVED; no real printer, email or checkout integration.

**Checkpoint:** Note the expected state before moving on.

### Step 9. Document

Save a fictional trace showing state after each operation and illustrate resuming a paused state without duplicating the task.

**Checkpoint:** State how this operation can be checked independently.

### Step 10. Repeat

Test duplicate request ID, network failure, missing approval and invalid quantity as separate cases with expected outcomes.

**Checkpoint:** Save a real output if observed, or explicitly mark tool test NOT RUN.

### Optional local Python component

~~~python
def next_state(state, approved=None):
    if state == 'WAITING_APPROVAL' and approved is True:
        return 'APPROVED'
    if state == 'WAITING_APPROVAL' and approved is False:
        return 'REJECTED'
    return state

assert next_state('WAITING_APPROVAL') == 'WAITING_APPROVAL'
assert next_state('WAITING_APPROVAL', False) == 'REJECTED'
~~~

Do not mistake a code example for a successful execution. When installing the named framework, confirm its current APIs against the official documentation rather than treating any illustrative snippet as universally compatible.


## 7. Worked example and answer inspection

**Worked result:** REQ01 progresses RECEIVED→VALIDATED→WAITING_APPROVAL; with explicit fictional reviewer decision 'reject', final REJECTED. No automatic approval exists and no printout occurs.

| Test | Expected result | Evidence status |
| --- | --- | --- |
| Permissions | Owned or authorized synthetic data | PASS / FAIL / NOT RUN |
| Correct example | Reproduces the worked result | PASS / FAIL / SIMULATED |
| Bad input or unsupported request | No silent acceptance or side effect | PASS / FAIL / NOT RUN |
| Actual platform run | Software identified and output recorded | PASS / FAIL / NOT RUN |
| Ethical/privacy gate | No leaked confidential data, no unapproved actions | PASS / FAIL / NOT RUN |

**Why this matters:** A fluent answer may still be incorrect. Model scores depend on datasets and labels; a one-query or one-screen demonstration never establishes operational safety or general reliability.

## 8. Try independently

**Changed exercise:** Use REQ02 with 3 copies × ₦50 = ₦150; add a missing reviewer, a duplicate request ID and a single permitted approval event, then design transition table.

Hand in (a) your input/source or invented dataset, (b) code/configuration or paper diagram, (c) expected and observed output, (d) one invalid case and expected safe response, (e) a short limitations note and (f) the honest table above.

**Model answer:** Price is ₦150. Missing reviewer remains WAITING_APPROVAL; duplicate ID must be deduplicated; only explicitly authorized approval transitions to APPROVED.

## 9. Troubleshooting and common misconceptions

- Tool will not launch: check actual platform support, available memory, package compatibility and official installation guidance.
- Output differs from worked example: check data, versions, input formats, randomness and hidden model downloads before changing the answer key.
- Missing value: use a documented missing/error state, never zero by convenience.
- A framework reports success: separately check correctness, authorization, privacy and accessibility.
- Code or documentation appears current but will not import: use exact installed API reference; note **unverified syntax** where you only designed a workflow.
- Resource, account or access barrier: complete an honest paper equivalent and schedule separate device assessment.

**Safety boundary:** A persisted graph needs protected storage, replay safety and human accountability. An 'interrupt' alone is not permission for side effects.

## 10. Knowledge check and solutions

1. **What makes a lab repeatable?** Original inputs, tools/versions, ordered steps and observed or expected results.
2. **Why have a gold answer?** So evaluation does not use the generated result as its own judge.
3. **When is an answer unknown?** When given evidence cannot support the claim.
4. **What if a button or API differs?** Consult the current tool documentation and state version-specific differences.
5. **Does writing a workflow deploy it?** No; deployed and tested require independent evidence.

## 11. Assessment and marking

| Criterion | Marks |
| --- | ---: |
| Concepts, scope and prerequisites explained | 5 |
| Safety and data/licence checks | 5 |
| Correct guided example and diagram | 5 |
| Independent changed case | 5 |
| Error handling, limitations and verification | 5 |
| Clear reproducible evidence | 5 |
| **Total** | **30** |

**Target:** 24/30 with no critical privacy or authorization breach. A written paper exercise is never marked as a verified software run.

## 12. Offline route, accessibility and teaching notes

Provide text alternatives for every diagram, large print, descriptive headings and short instructions. Offer a guided class demo on a shared approved device where tool availability is limited. Avoid large forced downloads or creating consumer accounts for under-age learners. Check results with a real novice and version-specific software trial before marking classroom validation complete.

## 13. Official reading and curricular progress

**Official reference:** https://docs.langchain.com/oss/python/langgraph/overview  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Review status:** Written lesson only; app-version execution, domain expertise review and actual novice test still pending.

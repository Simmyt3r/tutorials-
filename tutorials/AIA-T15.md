# AIA-T15: n8n: Automate a Dummy Request with a Human Approval Gate

**Module ID:** AIA-T15  
**Track:** Applied AI · One-tool guided practical  
**Intended learner:** Basic ICT graduate progressing through AI foundations, possibly on a low-spec Windows PC or Android phone  
**Prerequisites:** [AIA-T11](AIA-T11.md), [SDE02](SDE02.md)  
**Practical outcome:** Complete a small authorized n8n workflow builder with manual trigger and synthetic items exercise, verify the expected output and explain what is not proved.  
**Estimated duration:** 4–6 hours including guided and independent practice  
**Named tool:** n8n workflow builder with manual trigger and synthetic items  
**Access and cost:** Free/paper alternative for conceptual learning; product may have account, internet, age, licensing, subscription or hardware limits. Check actual access before use.  
**Content status:** Authored Markdown; no vendor UI run or real novice pilot is claimed.  
**Last tested software version:** NOT TESTED. Record observed versions and dates only during a real pilot.

## 1. Begin with a task a beginner can imagine

Practice request {"task":"Print practice worksheet","copies":2,"unit_price":40}; expected amount ₦80. A human must approve the proposed amount before any simulated action.

**The finished example should show:** For copies=2 and unit_price=₦40, amount=₦80. For copies='two', status=INVALID. Without an actual approving human, no output should claim 'authorized'.

Before any installation, tell learners why this example is *practice only*. A good result must be reproducible by another learner, rather than merely sounding impressive.

## 2. Objectives and beginner confidence check

By the end learners can (1) explain the tool's main job, (2) prepare an authorized and safe input, (3) follow a named tool's main workflow or mark a simulation honestly, (4) check the output against independent facts, and (5) complete a changed-data challenge alone.

**Recovery for missing knowledge:** Revisit [AIA-T11](AIA-T11.md), [SDE02](SDE02.md). Before using an AI model or workflow platform, make sure basic computer file operations and privacy concepts are not being assumed without teaching.

## 3. Everyday analogy and diagram

Think of the tool as an assistant at a practice office: it can prepare a draft or carry out a small calculation, but the person responsible must approve correctness before it is used.

~~~mermaid
flowchart LR
  A["Choose permitted dummy input"]
  B["Check access and tool limits"]
  C["Perform guided activity"]
  D["Validate output against truth"]
  E["Handle error/uncertainty"]
  F["Assess changed-data task"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Accessible text alternative:** 1. Choose permitted dummy input; 2. Check access and tool limits; 3. Perform guided activity; 4. Validate output against truth; 5. Handle error/uncertainty; 6. Assess changed-data task. A learner may draw these boxes on paper and narrate the process without viewing the image.

## 4. New terms explained

| Term | Plain English | Example |
| --- | --- | --- |
| Tool | Specific application used in this lesson | n8n workflow builder with manual trigger and synthetic items |
| Synthetic | Invented practice information | Practice event or dummy record |
| Input | Data put into the task | A fictional sentence or amount |
| Output | Result the tool produces | Generated poster, JSON or answer |
| Evidence | What was really done or observed | Actual output, or NOT RUN |
| Verification | Independent check against source | Compare expected and observed |
| Failure branch | Safe path when task does not work | Stop, record reason, use paper route |

**Mini-check:** Explain in your own words why a generated or displayed output is not automatic proof that an input is correct or a system is safe.

## 5. Tools, setup and safe starting material

- **Tool:** n8n workflow builder with manual trigger and synthetic items; refer to official documentation before installing and review actual machine/account limits.
- **Folder:** `practice-aia-t15` on a device you own or may use.
- **Input:** Use the fictional practice material above, not somebody else's photographs, clinical notes, secrets, copyrighted textbook sections or private messages.
- **No-account alternative:** Use the diagrams and paper input/output tables, label the tool action **NOT RUN**, and arrange a separate supervised actual-tool check when possible.
- **Limits:** Do not connect payment accounts, email recipients or production webhooks. Workflow runs may log data; never use personal records.

## 6. Guided example: do this one action at a time

### Step 1: Prepare

Define input schema for dummy request task, copies, unit_price and accepted status; no payments, messages or actual document printing.

**Checkpoint:** State exactly what is fictional or approved.

### Step 2: Identify the safe inputs

Sketch flow Manual Trigger → Set/Edit Fields → Validate → Human review checkpoint → Approved/Rejected output.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 3: Confirm prerequisites

Choose an authorized n8n workspace or local instance and check version, quotas and provider data handling before starting.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 4: Perform the task

Create manual trigger and add static request fields task, copies=2, unit_price=40; keep workflow offline or test-only.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 5: Inspect output

Calculate amount using a simple expression or Code node using approved documented syntax; expected 2×40=80.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 6: Check the rules

Validate copies is positive integer and unit_price nonnegative; reject an invalid copies='two' value.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 7: Try an edge case

Add a human-approval step appropriate to actual edition/capabilities, or *pause and document an approval protocol* rather than inventing a button.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 8: Assess limitations

On approved branch only, set mock status APPROVED; on rejected branch output REJECTED with reason. Do not send email or invoke external endpoints.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 9: Document recovery

Run once with permitted mock workflow, inspect item/output at each node and record observed success or NOT RUN.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 10: Record evidence

Create failure handling for unavailable approval, duplicates and retries; document why idempotency matters before any real-world automation.

**Checkpoint:** Record tool execution as PASS, FAIL, NOT RUN or SIMULATED; do not invent an observed screen.



## 7. We practise together: predict, then verify

**Worked example and answer:** For copies=2 and unit_price=₦40, amount=₦80. For copies='two', status=INVALID. Without an actual approving human, no output should claim 'authorized'.

Make a table with these columns:

| Task / claim | Expected fact or result | Actual observation | State |
| --- | --- | --- | --- |
| Input approval | Owned dummy material | Write source/permission | PASS / FAIL / NOT RUN |
| Tool interaction | Valid output or controlled error | Capture *only if observed* | PASS / FAIL / NOT RUN |
| Independent check | Matches paper computation or source | Show verification | VERIFIED / UNSUPPORTED |
| Privacy and access | No private data or exposed service | Document condition | PASS / FAIL / NOT RUN |
| Reader teach-back | Can explain limit without hints | Facilitator records later | PENDING |

## 8. Try it independently (different values or content)

**Task:** Build paper or owned n8n variant with copies=3, unit_price=₦50, approval PENDING and a rejected negative-quantity branch.

**Submission:** The task statement, invented data, copy of the prompt/diagram/code where relevant, actual version and tool response if seen, independent calculation/source check, one error and its recovery, and the evidence table above.

**Model answer and marking key:** Amount ₦150 on valid request, but no action until approval; negative or string quantity is invalid. Approval evidence must identify a real authorized reviewer or clearly simulated role.

Do not hand the answer to learners before they attempt the problem. Where an exact software feature has changed, assess the concept fairly with an accessible alternative instead of asking the learner to invent a screenshot.

## 9. Troubleshooting and what not to assume

| Symptom | Likely check | Safe response |
| --- | --- | --- |
| Cannot open software | OS, hardware, eligibility, network or plan | Read official compatibility guidance; do not force payment |
| Missing option | UI/version has changed | Record observed UI and adapt documented workflow |
| Incorrect factual output | Source is missing, model guessed, or format is wrong | Recheck original data; correct rather than trusting generated prose |
| Unknown field / empty response | Data or model not available | Mark UNKNOWN/ERROR, never make up a value |
| Exposed key, unrestricted endpoint or personal data | Privacy/access controls missing | Stop and escalate to owner, rotate compromised secrets if necessary |
| Test only drafted on paper | Named software was not executed | Mark NOT RUN; separate conceptual grade |

**Topic-specific limit:** Do not connect payment accounts, email recipients or production webhooks. Workflow runs may log data; never use personal records.

## 10. Knowledge questions with worked answers

1. **Why use fictional inputs?** To protect users while practising repeatable steps.
2. **Does a fast AI answer mean it is accurate?** No; compare with data or trustworthy sources.
3. **How do you mark an unavailable tool?** NOT RUN, not PASS.
4. **What should happen if the task is unauthorised?** Stop; request proper permission and document the scope.
5. **Why change the independent example?** To show skill transfer, not copying.

## 11. Real-world mini-project

Explain how a responsible team might use this workflow on approved business or academic material. Your one-page design should include owner, exact data category, purpose, expected output, human checker, audit trail and rollback/incident route. **No live integration is required.**

## 12. Assessment rubric (30 marks)

| Criterion | Points | Evidence |
| --- | ---: | --- |
| Clear objective and vocabulary | 4 | Learner explains input/output and limits |
| Safe setup and permission | 5 | Account/device/data scope recorded |
| Guided procedure | 6 | Actions documented with checkpoints |
| Independent variation | 6 | Correct new-data result |
| Verification and troubleshooting | 5 | Evidence-based acceptance/recovery |
| Accessibility and honest record | 4 | Text diagram, NOT RUN labels as needed |
| **Total** | **30** | |

**Target:** 24/30 without a serious data/authorization violation. Passing the paper track is not proof of skill operating named software.

## 13. Instructor delivery and accessibility

Show the finished example before the interface. Teach in 10–15 minute portions, allow shared-device groups, printable screenshots with full text alternatives, and mobile/paper routes. Assess an actual novice separately before claiming these steps are beginner-validated. Record real tested vendor versions after an observed execution.

## 14. Reference and next topic

**Official starting reference:** https://docs.n8n.io/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**End-of-lesson status:** Written draft completed; human pilot, actual software tests and production readiness are still outstanding.

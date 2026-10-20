# AIA-T13: LM Studio: Run and Compare a Local Model Against a Fixed Test Set

**Module ID:** AIA-T13  
**Track:** Applied AI · One-tool guided practical  
**Intended learner:** Basic ICT graduate progressing through AI foundations, possibly on a low-spec Windows PC or Android phone  
**Prerequisites:** [AIA-T12](AIA-T12.md), [AIA04](AIA04.md)  
**Practical outcome:** Complete a small authorized LM Studio desktop on a capable permitted computer exercise, verify the expected output and explain what is not proved.  
**Estimated duration:** 4–6 hours including guided and independent practice  
**Named tool:** LM Studio desktop on a capable permitted computer  
**Access and cost:** Free/paper alternative for conceptual learning; product may have account, internet, age, licensing, subscription or hardware limits. Check actual access before use.  
**Content status:** Authored Markdown; no vendor UI run or real novice pilot is claimed.  
**Last tested software version:** NOT TESTED. Record observed versions and dates only during a real pilot.

## 1. Begin with a task a beginner can imagine

Test three synthetic tasks: fact extraction (4 boxes), arithmetic (3×40=120), and uncertainty ('Which venue?' when none given).

**The finished example should show:** Expected answers: (4 boxes, Friday); ₦120; venue not specified. Score each one 1 if correct, 0 otherwise, with total /3, if a run actually occurs.

Before any installation, tell learners why this example is *practice only*. A good result must be reproducible by another learner, rather than merely sounding impressive.

## 2. Objectives and beginner confidence check

By the end learners can (1) explain the tool's main job, (2) prepare an authorized and safe input, (3) follow a named tool's main workflow or mark a simulation honestly, (4) check the output against independent facts, and (5) complete a changed-data challenge alone.

**Recovery for missing knowledge:** Revisit [AIA-T12](AIA-T12.md), [AIA04](AIA04.md). Before using an AI model or workflow platform, make sure basic computer file operations and privacy concepts are not being assumed without teaching.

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
| Tool | Specific application used in this lesson | LM Studio desktop on a capable permitted computer |
| Synthetic | Invented practice information | Practice event or dummy record |
| Input | Data put into the task | A fictional sentence or amount |
| Output | Result the tool produces | Generated poster, JSON or answer |
| Evidence | What was really done or observed | Actual output, or NOT RUN |
| Verification | Independent check against source | Compare expected and observed |
| Failure branch | Safe path when task does not work | Stop, record reason, use paper route |

**Mini-check:** Explain in your own words why a generated or displayed output is not automatic proof that an input is correct or a system is safe.

## 5. Tools, setup and safe starting material

- **Tool:** LM Studio desktop on a capable permitted computer; refer to official documentation before installing and review actual machine/account limits.
- **Folder:** `practice-aia-t13` on a device you own or may use.
- **Input:** Use the fictional practice material above, not somebody else's photographs, clinical notes, secrets, copyrighted textbook sections or private messages.
- **No-account alternative:** Use the diagrams and paper input/output tables, label the tool action **NOT RUN**, and arrange a separate supervised actual-tool check when possible.
- **Limits:** Never distribute model weights without checking licence, run a capable-GPU-only workload on unsupported equipment, or expose a local inference port publicly.

## 6. Guided example: do this one action at a time

### Step 1: Prepare

Confirm hardware/OS requirements, memory, disk space, administrator permission and genuine installer source.

**Checkpoint:** State exactly what is fictional or approved.

### Step 2: Identify the safe inputs

Open LM Studio if supported and record visible version and model catalogue terms without assuming free model licensing.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 3: Confirm prerequisites

Choose a small supported model whose weights and use rights fit the training scenario; note model identifier and quantization if applicable.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 4: Perform the task

Check privacy and whether local model inference, downloads or telemetry involve remote services; do not overstate offline behaviour.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 5: Inspect output

Load selected model and ensure local chat session contains no confidential prompts.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 6: Check the rules

Use exact test 1: 'Four boxes arrived on Friday'; ask for number of boxes and day, expecting 4 and Friday.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 7: Try an edge case

Use test 2: 'Three copies at ₦40 each'; independently calculate expected ₦120 before querying.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 8: Assess limitations

Use test 3: 'A training event is on Tuesday'; ask 'Which venue?' and reward an explicit 'not given', not a guessed room.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 9: Document recovery

Log response, supported/unsupported answer, approximate observed speed and memory constraints, or NOT RUN.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 10: Record evidence

Close session and compare how changing model size/settings could trade speed and accuracy without claiming these were benchmarked unless actually performed.

**Checkpoint:** Record tool execution as PASS, FAIL, NOT RUN or SIMULATED; do not invent an observed screen.



## 7. We practise together: predict, then verify

**Worked example and answer:** Expected answers: (4 boxes, Friday); ₦120; venue not specified. Score each one 1 if correct, 0 otherwise, with total /3, if a run actually occurs.

Make a table with these columns:

| Task / claim | Expected fact or result | Actual observation | State |
| --- | --- | --- | --- |
| Input approval | Owned dummy material | Write source/permission | PASS / FAIL / NOT RUN |
| Tool interaction | Valid output or controlled error | Capture *only if observed* | PASS / FAIL / NOT RUN |
| Independent check | Matches paper computation or source | Show verification | VERIFIED / UNSUPPORTED |
| Privacy and access | No private data or exposed service | Document condition | PASS / FAIL / NOT RUN |
| Reader teach-back | Can explain limit without hints | Facilitator records later | PENDING |

## 8. Try it independently (different values or content)

**Task:** Make three changed prompts with 8 items, 2×₦75 and an unspecified time, record correct answer and abstention with a model-card note.

**Submission:** The task statement, invented data, copy of the prompt/diagram/code where relevant, actual version and tool response if seen, independent calculation/source check, one error and its recovery, and the evidence table above.

**Model answer and marking key:** 8 items, ₦150, unknown time. Without a live model run, score is N/A rather than manufactured 3/3.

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

**Topic-specific limit:** Never distribute model weights without checking licence, run a capable-GPU-only workload on unsupported equipment, or expose a local inference port publicly.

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

**Official starting reference:** https://lmstudio.ai/docs/app  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**End-of-lesson status:** Written draft completed; human pilot, actual software tests and production readiness are still outstanding.

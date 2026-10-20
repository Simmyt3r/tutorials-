# AIA-T12: Ollama: Inspect a Small Local Model and Its Resource Limits

**Module ID:** AIA-T12  
**Track:** Applied AI · One-tool guided practical  
**Intended learner:** Basic ICT graduate progressing through AI foundations, possibly on a low-spec Windows PC or Android phone  
**Prerequisites:** [AIA-T11](AIA-T11.md), [AIA04](AIA04.md)  
**Practical outcome:** Complete a small authorized Ollama command-line application on a capable owned computer exercise, verify the expected output and explain what is not proved.  
**Estimated duration:** 4–6 hours including guided and independent practice  
**Named tool:** Ollama command-line application on a capable owned computer  
**Access and cost:** Free/paper alternative for conceptual learning; product may have account, internet, age, licensing, subscription or hardware limits. Check actual access before use.  
**Content status:** Authored Markdown; no vendor UI run or real novice pilot is claimed.  
**Last tested software version:** NOT TESTED. Record observed versions and dates only during a real pilot.

## 1. Begin with a task a beginner can imagine

Prompt a locally available small model to summarize 'A community workshop has 5 seats and begins at 09:00'. Compare every factual claim with the original.

**The finished example should show:** Original has 5 seats at 09:00; a summary may include only those supported facts. No specific model output or tokens-per-second metric is preclaimed.

Before any installation, tell learners why this example is *practice only*. A good result must be reproducible by another learner, rather than merely sounding impressive.

## 2. Objectives and beginner confidence check

By the end learners can (1) explain the tool's main job, (2) prepare an authorized and safe input, (3) follow a named tool's main workflow or mark a simulation honestly, (4) check the output against independent facts, and (5) complete a changed-data challenge alone.

**Recovery for missing knowledge:** Revisit [AIA-T11](AIA-T11.md), [AIA04](AIA04.md). Before using an AI model or workflow platform, make sure basic computer file operations and privacy concepts are not being assumed without teaching.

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
| Tool | Specific application used in this lesson | Ollama command-line application on a capable owned computer |
| Synthetic | Invented practice information | Practice event or dummy record |
| Input | Data put into the task | A fictional sentence or amount |
| Output | Result the tool produces | Generated poster, JSON or answer |
| Evidence | What was really done or observed | Actual output, or NOT RUN |
| Verification | Independent check against source | Compare expected and observed |
| Failure branch | Safe path when task does not work | Stop, record reason, use paper route |

**Mini-check:** Explain in your own words why a generated or displayed output is not automatic proof that an input is correct or a system is safe.

## 5. Tools, setup and safe starting material

- **Tool:** Ollama command-line application on a capable owned computer; refer to official documentation before installing and review actual machine/account limits.
- **Folder:** `practice-aia-t12` on a device you own or may use.
- **Input:** Use the fictional practice material above, not somebody else's photographs, clinical notes, secrets, copyrighted textbook sections or private messages.
- **No-account alternative:** Use the diagrams and paper input/output tables, label the tool action **NOT RUN**, and arrange a separate supervised actual-tool check when possible.
- **Limits:** Model downloads may be large; some PCs cannot host them. Exposing Ollama beyond loopback or enabling unreviewed plugins may leak access. No production service.

## 6. Guided example: do this one action at a time

### Step 1: Prepare

Check memory, storage, CPU/GPU support, operating system and disk capacity before downloading any large model. No special GPU is assumed.

**Checkpoint:** State exactly what is fictional or approved.

### Step 2: Identify the safe inputs

Use official Ollama installation guidance for your OS; record actual version or NOT RUN rather than guessing.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 3: Confirm prerequisites

Decide on a small, appropriately licensed model whose size fits hardware; inspect publisher, licence and exact version/tag.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 4: Perform the task

Check where model weights, prompts, logs and caches may be stored; do not assume 'local' means zero network or private in every configuration.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 5: Inspect output

If capable and authorized, pull a chosen model using the documented ollama pull MODEL_TAG command, replacing MODEL_TAG only with a verified public model identifier.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 6: Check the rules

Use ollama run MODEL_TAG for a harmless synthetic prompt, and capture the output without any personal data.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 7: Try an edge case

Compare generated sentences with the original 5-seat, 09:00 facts. Mark invented place or date as unsupported.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 8: Assess limitations

Record observed latency, model size, RAM/load symptoms and whether internet access was required for first download.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 9: Document recovery

Try a second changed text of 6 seats, 10:30, compare outcomes and whether context resets between sessions.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 10: Record evidence

Stop model session, record safe model/cache cleanup options from official documentation and distinguish planned from executed resource tests.

**Checkpoint:** Record tool execution as PASS, FAIL, NOT RUN or SIMULATED; do not invent an observed screen.



## 7. We practise together: predict, then verify

**Worked example and answer:** Original has 5 seats at 09:00; a summary may include only those supported facts. No specific model output or tokens-per-second metric is preclaimed.

Make a table with these columns:

| Task / claim | Expected fact or result | Actual observation | State |
| --- | --- | --- | --- |
| Input approval | Owned dummy material | Write source/permission | PASS / FAIL / NOT RUN |
| Tool interaction | Valid output or controlled error | Capture *only if observed* | PASS / FAIL / NOT RUN |
| Independent check | Matches paper computation or source | Show verification | VERIFIED / UNSUPPORTED |
| Privacy and access | No private data or exposed service | Document condition | PASS / FAIL / NOT RUN |
| Reader teach-back | Can explain limit without hints | Facilitator records later | PENDING |

## 8. Try it independently (different values or content)

**Task:** For fictional lesson '7 books must be returned Friday at 14:00', request a four-line local summary and flag any invented penalty, library address or price.

**Submission:** The task statement, invented data, copy of the prompt/diagram/code where relevant, actual version and tool response if seen, independent calculation/source check, one error and its recovery, and the evidence table above.

**Model answer and marking key:** A successful lab records exact model tag, hardware, two prompts, actual outputs and checked facts; a paper simulation is a conceptual pass, not evidence of local model operation.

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

**Topic-specific limit:** Model downloads may be large; some PCs cannot host them. Exposing Ollama beyond loopback or enabling unreviewed plugins may leak access. No production service.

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

**Official starting reference:** https://docs.ollama.com/quickstart  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**End-of-lesson status:** Written draft completed; human pilot, actual software tests and production readiness are still outstanding.

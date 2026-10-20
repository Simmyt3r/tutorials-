# AIA-T16: Flowise: Visually Retrieve Answers from Three Approved Notes

**Module ID:** AIA-T16  
**Track:** Applied AI · One-tool guided practical  
**Intended learner:** Basic ICT graduate progressing through AI foundations, possibly on a low-spec Windows PC or Android phone  
**Prerequisites:** [AIA-T11](AIA-T11.md), [AIA04](AIA04.md)  
**Practical outcome:** Complete a small authorized Flowise visual workflow, with paper retrieval alternative exercise, verify the expected output and explain what is not proved.  
**Estimated duration:** 4–6 hours including guided and independent practice  
**Named tool:** Flowise visual workflow, with paper retrieval alternative  
**Access and cost:** Free/paper alternative for conceptual learning; product may have account, internet, age, licensing, subscription or hardware limits. Check actual access before use.  
**Content status:** Authored Markdown; no vendor UI run or real novice pilot is claimed.  
**Last tested software version:** NOT TESTED. Record observed versions and dates only during a real pilot.

## 1. Begin with a task a beginner can imagine

Three synthetic text notes: A 'Workshop starts Monday 09:00'; B 'Venue is Training Room'; C 'Entry fee is ₦0'. Correct answer to 'Where and when?' cites A+B only.

**The finished example should show:** Answer: Monday 09:00 in Training Room, supported by notes A and B. Fee ₦0 is in C; no registration URL is supplied.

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
| Tool | Specific application used in this lesson | Flowise visual workflow, with paper retrieval alternative |
| Synthetic | Invented practice information | Practice event or dummy record |
| Input | Data put into the task | A fictional sentence or amount |
| Output | Result the tool produces | Generated poster, JSON or answer |
| Evidence | What was really done or observed | Actual output, or NOT RUN |
| Verification | Independent check against source | Compare expected and observed |
| Failure branch | Safe path when task does not work | Stop, record reason, use paper route |

**Mini-check:** Explain in your own words why a generated or displayed output is not automatic proof that an input is correct or a system is safe.

## 5. Tools, setup and safe starting material

- **Tool:** Flowise visual workflow, with paper retrieval alternative; refer to official documentation before installing and review actual machine/account limits.
- **Folder:** `practice-aia-t16` on a device you own or may use.
- **Input:** Use the fictional practice material above, not somebody else's photographs, clinical notes, secrets, copyrighted textbook sections or private messages.
- **No-account alternative:** Use the diagrams and paper input/output tables, label the tool action **NOT RUN**, and arrange a separate supervised actual-tool check when possible.
- **Limits:** Avoid paid API calls without consent and do not assume retrieved text is correct simply because its node is green. Use only permission-cleared content.

## 6. Guided example: do this one action at a time

### Step 1: Prepare

Write three owned plain-text notes with IDs A, B, C and exact short contents; save as UTF-8 in practice folder.

**Checkpoint:** State exactly what is fictional or approved.

### Step 2: Identify the safe inputs

Define expected QA pairs before choosing any model: start day/time=A; venue=B; fee=C.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 3: Confirm prerequisites

Review Flowise official installation and supported nodes, version and network exposure; use local/authorized workspace only.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 4: Perform the task

Sketch conceptual graph documents → chunk/load → retriever → answer generator → citations/verification. Distinguish nodes actually available in installed version.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 5: Inspect output

Build a tiny document-loading stage with only the three authorized notes if interface supports it; do not connect school/private Drive data.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 6: Check the rules

Configure retrieval to return at most two small relevant notes for 'Where and when?' and inspect actual matched IDs.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 7: Try an edge case

Use an approved local model/API only if available and data terms allow it; otherwise manually compose an answer from retrieved evidence rather than pretending an LLM run.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 8: Assess limitations

Check expected answer 'Monday 09:00 in Training Room' and show which source supports each claim.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 9: Document recovery

Ask adversarial 'What is the registration URL?' and require unknown/no URL rather than fabricated link.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 10: Record evidence

Document retrieved chunks, any model prompt output, model/API costs, missing document behaviour and a limitations card.

**Checkpoint:** Record tool execution as PASS, FAIL, NOT RUN or SIMULATED; do not invent an observed screen.



## 7. We practise together: predict, then verify

**Worked example and answer:** Answer: Monday 09:00 in Training Room, supported by notes A and B. Fee ₦0 is in C; no registration URL is supplied.

Make a table with these columns:

| Task / claim | Expected fact or result | Actual observation | State |
| --- | --- | --- | --- |
| Input approval | Owned dummy material | Write source/permission | PASS / FAIL / NOT RUN |
| Tool interaction | Valid output or controlled error | Capture *only if observed* | PASS / FAIL / NOT RUN |
| Independent check | Matches paper computation or source | Show verification | VERIFIED / UNSUPPORTED |
| Privacy and access | No private data or exposed service | Document condition | PASS / FAIL / NOT RUN |
| Reader teach-back | Can explain limit without hints | Facilitator records later | PENDING |

## 8. Try it independently (different values or content)

**Task:** Write notes D 'Tuesday 15:00', E 'Computer Lab', F 'Bring notebook', and design a query requiring D+E. What should happen for unknown instructor name?

**Submission:** The task statement, invented data, copy of the prompt/diagram/code where relevant, actual version and tool response if seen, independent calculation/source check, one error and its recovery, and the evidence table above.

**Model answer and marking key:** Correct response is Tuesday 15:00 in Computer Lab; instructor is unspecified and must not be invented.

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

**Topic-specific limit:** Avoid paid API calls without consent and do not assume retrieved text is correct simply because its node is green. Use only permission-cleared content.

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

**Official starting reference:** https://docs.flowiseai.com/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**End-of-lesson status:** Written draft completed; human pilot, actual software tests and production readiness are still outstanding.

# AIA-T11: Python API Client: Parse JSON, Handle Failures and Protect Secrets

**Module ID:** AIA-T11  
**Track:** Applied AI · One-tool guided practical  
**Intended learner:** Basic ICT graduate progressing through AI foundations, possibly on a low-spec Windows PC or Android phone  
**Prerequisites:** [SDE02](SDE02.md), [SDE-T01](SDE-T01.md), [AIA03](AIA03.md)  
**Practical outcome:** Complete a small authorized Python 3 standard library HTTP client with an owned local JSON endpoint exercise, verify the expected output and explain what is not proved.  
**Estimated duration:** 4–6 hours including guided and independent practice  
**Named tool:** Python 3 standard library HTTP client with an owned local JSON endpoint  
**Access and cost:** Free/paper alternative for conceptual learning; product may have account, internet, age, licensing, subscription or hardware limits. Check actual access before use.  
**Content status:** Authored Markdown; no vendor UI run or real novice pilot is claimed.  
**Last tested software version:** NOT TESTED. Record observed versions and dates only during a real pilot.

## 1. Begin with a task a beginner can imagine

Read local sample JSON {"status":"ok","minutes":75} from a loopback-only practice server and reject a missing or wrong-typed minutes field.

**The finished example should show:** Expected parsed result prints 75 for the local file. Missing field, minutes='75' string, or server offline must raise or report a controlled error, never silently succeed.

Before any installation, tell learners why this example is *practice only*. A good result must be reproducible by another learner, rather than merely sounding impressive.

## 2. Objectives and beginner confidence check

By the end learners can (1) explain the tool's main job, (2) prepare an authorized and safe input, (3) follow a named tool's main workflow or mark a simulation honestly, (4) check the output against independent facts, and (5) complete a changed-data challenge alone.

**Recovery for missing knowledge:** Revisit [SDE02](SDE02.md), [SDE-T01](SDE-T01.md), [AIA03](AIA03.md). Before using an AI model or workflow platform, make sure basic computer file operations and privacy concepts are not being assumed without teaching.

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
| Tool | Specific application used in this lesson | Python 3 standard library HTTP client with an owned local JSON endpoint |
| Synthetic | Invented practice information | Practice event or dummy record |
| Input | Data put into the task | A fictional sentence or amount |
| Output | Result the tool produces | Generated poster, JSON or answer |
| Evidence | What was really done or observed | Actual output, or NOT RUN |
| Verification | Independent check against source | Compare expected and observed |
| Failure branch | Safe path when task does not work | Stop, record reason, use paper route |

**Mini-check:** Explain in your own words why a generated or displayed output is not automatic proof that an input is correct or a system is safe.

## 5. Tools, setup and safe starting material

- **Tool:** Python 3 standard library HTTP client with an owned local JSON endpoint; refer to official documentation before installing and review actual machine/account limits.
- **Folder:** `practice-aia-t11` on a device you own or may use.
- **Input:** Use the fictional practice material above, not somebody else's photographs, clinical notes, secrets, copyrighted textbook sections or private messages.
- **No-account alternative:** Use the diagrams and paper input/output tables, label the tool action **NOT RUN**, and arrange a separate supervised actual-tool check when possible.
- **Limits:** Never point a practice client at public endpoints without permission, create secrets in a Git commit, or retry failed paid requests without bounds.

## 6. Guided example: do this one action at a time

### Step 1: Prepare

Create a new training folder containing only fictional sample-data.json and client.py. Keep credentials out of files.

**Checkpoint:** State exactly what is fictional or approved.

### Step 2: Identify the safe inputs

Write expected JSON fields status (string) and minutes (integer) before network requests.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 3: Confirm prerequisites

Check python --version and the official local environment setup; log actual interpreter only when observed.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 4: Perform the task

Create sample-data.json containing exactly the worked JSON and review that no sensitive values are present.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 5: Inspect output

For local demonstration only, start python -m http.server 8765 --bind 127.0.0.1 in the same owned folder; this is a static JSON practice endpoint, not a production AI API.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 6: Check the rules

Use urllib.request.urlopen with timeout=5 to request http://127.0.0.1:8765/sample-data.json; parse with json.load and catch HTTPError, URLError, timeout and JSONDecodeError.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 7: Try an edge case

Require a dictionary, status == 'ok' and minutes a nonnegative integer (not bool); print total only when validation passes.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 8: Assess limitations

Stop the server and rerun to record connection error path; test malformed JSON or missing minutes in a separate disposable file.

**Checkpoint:** Explain what you expect to observe before going on.

### Step 9: Document recovery

Explain how real AI API calls may require billing, approved endpoint URL and environment-stored tokens; do not include any live key in source, logs or repository.

**Checkpoint:** Pause and compare the current result with your written expected outcome.

### Step 10: Record evidence

Record stdout/error actually observed or NOT RUN, sample files, a safe failure-handling policy and what was deliberately not tested.

**Checkpoint:** Record tool execution as PASS, FAIL, NOT RUN or SIMULATED; do not invent an observed screen.

### Optional source-code practical (copy into your own local test file)

~~~python
import json
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

url = 'http://127.0.0.1:8765/sample-data.json'
try:
    with urlopen(url, timeout=5) as response:
        payload = json.load(response)
    minutes = payload.get('minutes')
    if payload.get('status') != 'ok' or type(minutes) is not int or minutes < 0:
        raise ValueError('Invalid sample payload')
    print('minutes:', minutes)
except (HTTPError, URLError, TimeoutError, json.JSONDecodeError, ValueError) as error:
    print('Practice request failed:', type(error).__name__)
~~~

This illustrative code is not evidence it was executed on the reader's computer. Compare resulting output and errors with the stated checks, and keep secrets out of the file.


## 7. We practise together: predict, then verify

**Worked example and answer:** Expected parsed result prints 75 for the local file. Missing field, minutes='75' string, or server offline must raise or report a controlled error, never silently succeed.

Make a table with these columns:

| Task / claim | Expected fact or result | Actual observation | State |
| --- | --- | --- | --- |
| Input approval | Owned dummy material | Write source/permission | PASS / FAIL / NOT RUN |
| Tool interaction | Valid output or controlled error | Capture *only if observed* | PASS / FAIL / NOT RUN |
| Independent check | Matches paper computation or source | Show verification | VERIFIED / UNSUPPORTED |
| Privacy and access | No private data or exposed service | Document condition | PASS / FAIL / NOT RUN |
| Reader teach-back | Can explain limit without hints | Facilitator records later | PENDING |

## 8. Try it independently (different values or content)

**Task:** Change local JSON to {"status":"ok","minutes":60}, then to {"status":"ok","minutes":"sixty"}. Specify accepted/rejected outputs and show redacted evidence if run.

**Submission:** The task statement, invented data, copy of the prompt/diagram/code where relevant, actual version and tool response if seen, independent calculation/source check, one error and its recovery, and the evidence table above.

**Model answer and marking key:** Integer 60 is accepted; string 'sixty' rejected. A GET to local static server is a safe HTTP practice, not a verified AI-provider API integration.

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

**Topic-specific limit:** Never point a practice client at public endpoints without permission, create secrets in a Git commit, or retry failed paid requests without bounds.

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

**Official starting reference:** https://docs.python.org/3/library/urllib.request.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**End-of-lesson status:** Written draft completed; human pilot, actual software tests and production readiness are still outstanding.

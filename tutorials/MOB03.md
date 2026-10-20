# MOB03: Mobile App State, Local Storage, APIs and Failures

**Module ID:** MOB03  
**Pathway:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB02](MOB02.md), [F07](F07.md)  
**Outcome:** Explain, perform or accurately simulate the named beginner task and evaluate its limits.  
**Time:** 3–6 hours  
**Status:** Authored Markdown, not yet novice-tested or generally platform-verified.

## 1. What will we learn?

This exercise uses invented non-sensitive records. Learners start with familiar tasks, examine the output and retain a clear distinction between actual software execution and a paper design.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Toggle one task]-->B[Update state]
 B-->C[Attempt persistent save]
 C-->D{Saved?}
 D-->|Yes|E[Confirm saved]
 D-->|No|F[Explain and retry]
 E-->G[Optional authorized sync]
~~~

**Text alternative:** Begin with permitted inputs and a clear user goal, carry out steps in order, check actual result, handle errors and document unresolved issues.

## 3. Terms in plain language

UI state is displayed data. Persistence survives reload when storage is available. API exposes permitted server operations. Idempotency stops identical retries causing double actions. JSON is structured data notation.

## 4. Guided real-tool or simulated practical

1. Invent three task IDs: a Open Files, b Find Downloads, c Rename Practice Note, initially all undone. Treat labels separately from IDs.
2. Draw initial JSON state and one transition when a becomes done. Show that a screen checkbox is only a UI state until storage confirms persistence.
3. Use localStorage for a tiny non-sensitive browser training example; structured large data could use IndexedDB. Neither is a guarantee of permanent or encrypted user storage.
4. On an authorized local practice page, run the following sample in its browser console:

~~~javascript
const key = "practice-checklist-v1";
const initial = [{id:"a",done:false},{id:"b",done:false}];
const saved = localStorage.getItem(key);
const tasks = saved ? JSON.parse(saved) : initial;
tasks[0].done = true;
localStorage.setItem(key, JSON.stringify(tasks));
console.log(JSON.parse(localStorage.getItem(key)));
~~~

5. Check stored result and reload on the same origin to inspect persistence; repeat in a new profile to see the difference. If the browser blocks storage or JSON is invalid, this simplistic code can fail; production code needs try/catch and schema checks.
6. Plan an optional authenticated server sync. Never include API secrets in browser JS. Specify a stable idempotency key for duplicate retry and authorization to view/edit own data.
7. Design recovery: offline → local queue and Pending; unauthorized 401 → sign-in with draft intact; invalid 400 → helpful field message; server 503 → retry later without claiming success.
8. Explain toggle versus set-to-true: retrying a toggle may undo state; retrying an idempotent set operation should preserve intended final value.
9. Build test table: fresh load, save, reload, invalid JSON, quota denial, repeated tap, offline, server timeout and conflicting device edits.
10. Document actual browser version and observed console result if executed, otherwise submit state-transition paper simulation labelled NOT RUN.

## 5. Guided variation

Double-tap toggles selected task twice, undoing it. Change intent to setDone(true) and explain why idempotent operations are safer for retries.

## 6. Independent assignment

Design a persisted three-item checklist with schema version, error messages, retry strategy and a reload test plan. Run safely only on test origin if available.

**Hand in:** Source or annotated plan, output/expected output, privacy notes and a table of test ID, steps, expected, observed, PASS/FAIL/NOT RUN.

## 7. Worked answer and correctness criteria

When sample executes with working storage, first item becomes done and second remains false. Actual saving depends on origin, permissions and browser state.

## 8. Common issues and repairs

Invalid JSON: catch before parse. Quota denied: show not saved. Token in web source: remove/rotate. Duplicate POST: idempotency. Sync conflict: version and user decision.

## 9. Questions with answers

UI state same as saved storage? No. Is localStorage encrypted? No. What HTTP status is unauthorized? 401. Why idempotency? Safe retries. Are secrets in JS private? No.

## 10. Assessment rubric

| Category | Marks |
| --- | ---: |
| Understand the problem | 5 |
| Guided attempt or labelled simulation | 5 |
| Independent changed-data task | 5 |
| Correct output/verification | 5 |
| Troubleshooting and risk handling | 5 |
| Clear accessibility and privacy practice | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Software proficiency requires demonstrated actual operation; simulated plans alone are not evidence of execution.

## 11. Offline and accessibility fallback

Use printed data, labelled diagrams, keyboard alternatives and a simple calculator. If a tool is unavailable, label those tasks NOT RUN and explain expected result without fabricating screenshots.

## 12. Next lesson and sources

**Next:** [MOB04](MOB04.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage

**Editorial QA:** Written materials have not been assessed with independent new learners or certified as deployment-ready.

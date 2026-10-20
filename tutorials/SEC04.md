# SEC04: Web Risks, Secure Coding and Safe Testing Concepts

**Module ID:** SEC04  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [SEC03](SEC03.md), [SDE05](SDE05.md)  
**Practical outcome:** Identify input, authorization and session risks, then propose safe tests for a toy web application.  
**Estimated time:** 5–7 hours  
**Primary tool:** Paper threat cases plus local synthetic code  
**Cost / account / platform:** Free offline exercise; no scanning or testing real third-party sites  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Never trust browser-controlled input. Validation, authorization and output handling must happen at the correct backend boundary; a hidden UI control does not stop unauthorized requests.

**See the end product first:** Identify input, authorization and session risks, then propose safe tests for a toy web application. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC03](SEC03.md), [SDE05](SDE05.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Model sensitive operation"]
  B["Find trust boundary"]
  C["Select secure default"]
  D["Specify abuse-case test"]
  E["Check authorization"]
  F["Report remaining risk"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Model sensitive operation; 2. Find trust boundary; 3. Select secure default; 4. Specify abuse-case test; 5. Check authorization; 6. Report remaining risk. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Injection | Input changes a program/query unexpectedly | Unsafe SQL concatenation |
| XSS | Untrusted content executes as script | Unsafe HTML rendering |
| CSRF | Tricked browser sends unintended authenticated action | Unprotected state-changing request |
| IDOR/BOLA | Object access not checked for current user | Reading another record ID |
| Rate limit | Bound request frequency | Password attempts throttled |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Paper threat cases plus local synthetic code. Free offline exercise; no scanning or testing real third-party sites. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Identify input, authorization and session risks, then propose safe tests for a toy web application.

1. Use a made-up coursework portal: a user can view their own dummy note and add a harmless comment. There is no live endpoint.

2. Label inputs: note identifier, comment text, session state and server-side owner ID. Identify attacker-controlled values as untrusted, without exploiting anything.

3. Illustrate unsafe SQL string concatenation as a design anti-pattern; replace with parameterized query and explicit user-ID constraint.

4. Describe XSS conceptually: if a comment is treated as HTML instead of text, page rendering can become unsafe. Use escaping/auto-escaping; do not paste attack payloads.

5. Specify authorization policy: matching note ID alone is insufficient; server verifies authenticated user owns the resource.

6. Explain authentication, CSRF protection for state changes, safe cookie flags, HTTPS and safe error messages. Do not assume one mechanism prevents all risks.

7. Create defensive test table: own ID -> allow, different user ID -> deny, no session -> authenticate, malformed body -> reject, duplicate request -> defined behavior.

8. Check security headers and dependencies as categories to audit on a local demo; do not claim a checklist meets OWASP standards without actual review.

9. Write how to handle findings: reproduce only in approved lab, redact data, severity rationale, mitigation, regression check and responsible reviewer.

10. Plan accessibility and usability too: secure design should not demand arbitrary barriers or expose sensitive validation details.



## 7. Worked result and checks

An illustrative safe read query filters by both resource ID and authorized user ID. Unknown/mismatched ownership returns an indistinguishable denial without leaking another record's contents.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Threat-model a fictional appointment rescheduling form. Identify six abuse cases, six corresponding server-side controls and expected pass/fail behaviors.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

A sound answer includes owner authorization on every appointment, validated time and CSRF/session protections; relying on hidden buttons alone is invalid.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Frontend-only authorization; trusting user-submitted owner ID; storing plain passwords; exposing raw tracebacks; conducting unauthorized tests against public targets.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why begin with a clear outcome?** It lets you detect whether the exercise actually worked.
2. **Why separate sample evidence from real evidence?** Fictional data cannot support claims about people or an actual deployed system.
3. **How should an unperformed software action be recorded?** As **NOT RUN**, not PASS.
4. **What makes a claim reproducible?** Inputs, assumptions, steps, environment and expected checks are available.
5. **What must a good conclusion contain?** The specific result, correct scope, at least one limitation and an appropriately cautious claim.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** This is strictly defensive conceptual training. Active testing belongs only on deliberately created local labs or systems with explicit written permission.

## 14. References and next step

- **Next in this writing batch:** [SEC05](SEC05.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://owasp.org/www-project-top-ten/

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.

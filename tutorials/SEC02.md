# SEC02: Understand Operating Systems, Networks and Attack Surfaces

**Module ID:** SEC02  
**Track / level:** Cybersecurity Fundamentals · Level 4  
**Prerequisites:** [SEC01](SEC01.md), [F06](F06.md)  
**Practical outcome:** Draw a simple trust-boundary map and list defensible exposures in a synthetic LAN.  
**Estimated time:** 4–6 hours  
**Primary tool:** Pencil or local device's built-in info views  
**Cost / account / platform:** Free; any shared device requires owner permission  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

An attack surface is the set of places where unexpected input or access can reach a system. Understanding boundaries helps defenders prioritize sensible controls.

**See the end product first:** Draw a simple trust-boundary map and list defensible exposures in a synthetic LAN. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SEC01](SEC01.md), [F06](F06.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Identify system components"]
  B["Draw network boundary"]
  C["Trace a request"]
  D["Name exposure paths"]
  E["Apply baseline controls"]
  F["Document unknowns"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Identify system components; 2. Draw network boundary; 3. Trace a request; 4. Name exposure paths; 5. Apply baseline controls; 6. Document unknowns. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Operating system | Coordinates computer resources | Windows/Linux |
| Process | Running program | Browser |
| Network port | Number identifying service endpoint | 443 for HTTPS |
| Trust boundary | Change in access assumptions | Browser to server |
| Attack surface | Reachable points needing protection | Login form, update service |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Pencil or local device's built-in info views. Free; any shared device requires owner permission. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Draw a simple trust-boundary map and list defensible exposures in a synthetic LAN.

1. Draw imaginary classroom: three laptops -> Wi-Fi router -> internet -> training website. Mark which device owner authorizes inspection.

2. Label OS, browser, router, DNS, HTTPS, server and database; distinguish local machine compromise from server compromise.

3. Trace approved login request conceptually: user enters credentials in browser -> HTTPS transport -> server validation -> session -> database. No password logging.

4. List defensible surfaces: outdated software, exposed file sharing, unnecessary installed apps, browser extensions, weak login and unsafe downloads.

5. Compare confidentiality, integrity and availability risks for each component: private data disclosure, altered records and service outages.

6. Explain ports and services without instructing unauthorized probing. A listening service is not necessarily vulnerable.

7. Draw trust boundaries between user input and backend, between public and private networks, and between regular user and admin.

8. Recommend controls: software updates, host firewall, remove unused services, least privilege, device lock, protected wireless credentials and backups.

9. Create a simple configuration-review checklist limited to your own fictional or permitted machine; log 'not inspected' for anything beyond authorization.

10. Write two failure stories and recovery steps: internet outage versus server app exception. They require different evidence and owners.



## 7. Worked result and checks

Example: unsafe browser extension may read page content. A control is to audit installed extensions and limit permissions on an authorized device.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Map a fictional clinic training workstation and printer without using patient data. Identify three trust boundaries, five exposures and six controls.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

A strong diagram distinguishes workstation, local printer, router, external service and database; each boundary has explicit access assumptions.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Assuming HTTPS means website content is safe; treating every open port as a flaw; ignoring local data; scanning unfamiliar networks without consent.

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

**Safety boundary:** No packet capture, port scanning, traffic interception or endpoint modification beyond personally owned/explicitly authorized machines.

## 14. References and next step

- **Next in this writing batch:** [SEC03](SEC03.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://www.cisa.gov/cybersecurity

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.

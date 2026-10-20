# MOB01: Mobile Users, Touch Interfaces and Choosing PWA or Native

**Module ID:** MOB01  
**Pathway:** Mobile Application Development · Level 4  
**Prerequisites:** [E09](E09.md), [UX01](UX01.md)  
**Outcome:** Explain, perform or accurately simulate the named beginner task and evaluate its limits.  
**Time:** 3–6 hours  
**Status:** Authored Markdown, not yet novice-tested or generally platform-verified.

## 1. What will we learn?

This exercise uses invented non-sensitive records. Learners start with familiar tasks, examine the output and retain a clear distinction between actual software execution and a paper design.

## 2. Diagram

~~~mermaid
flowchart LR
 A[User needs]-->B[Compare mobile delivery]
 B-->C[Pick PWA or native]
 C-->D[Plan touch and offline]
 D-->E[Permission review]
 E-->F[Device testing]
~~~

**Text alternative:** Begin with permitted inputs and a clear user goal, carry out steps in order, check actual result, handle errors and document unresolved issues.

## 3. Terms in plain language

PWA is web-based app using a manifest and optionally a service worker. Native app is built for a device OS. Touch target is clickable/tappable area. Permission grants sensitive device capability. App shell is the core files of UI.

## 4. Guided real-tool or simulated practical

1. Invent a Practice Checklist app: five tasks that a user ticks and views later without creating an account. Use no personal student records.
2. Write three fictional user situations: small Android with prepaid data, keyboard-only desktop learner, and learner who enlarges text. These are hypotheses, not real interviews.
3. Make platform table with rows: responsive site, installable PWA, Capacitor Android wrapper, native Android app. Compare installation, offline storage, access to device features, update paths and maintenance.
4. Explain that having a web manifest does **not** prove an app works offline; service worker strategies and data persistence must be implemented and tested.
5. Sketch 320px-wide screen with Home heading, five labelled tasks, progress text such as 2 of 5, and Help. Do not make the main navigation require hovering.
6. List permissions this toy app does **not** need: camera, contacts, precise location, SMS and microphone. Requesting them without purpose is a product defect.
7. Define a proposed static asset budget of 300 KB compressed. This is a target, not measured transfer size. Plan to inspect real network requests later.
8. State cold-start versus warm-cache offline expectations: completely fresh install offline has no cache unless packaged assets were provided separately; previously loaded PWA may reopen cached content.
9. Select PWA as sensible initial route for a simple checklist, subject to requirements. Android packaging is optional if platform distribution/device features justify it.
10. Draft seven tests: first install, small display, no network after first load, no storage, enlarged font, disabled permission and reopen.

## 5. Guided variation

A request now requires barcode scanning. Discuss camera permission and no-camera fallback, and revisit whether a PWA can satisfy current platform API support.

## 6. Independent assignment

Compare PWA and Android app for a farm reference checklist: audience, decision table, permissions, six device tests and reasoned default.

**Hand in:** Source or annotated plan, output/expected output, privacy notes and a table of test ID, steps, expected, observed, PASS/FAIL/NOT RUN.

## 7. Worked answer and correctness criteria

A PWA is a plausible starting choice but cannot be called offline-ready before cache and device tests. Unrelated access permissions are rejected.

## 8. Common issues and repairs

Native assumed always superior: compare constraints. Manifest considered offline feature: explain service worker. Hover-only action: provide touch/keyboard. Huge app shell: profile.

## 9. Questions with answers

PWA stands for? Progressive Web App. Does manifest automatically cache pages? No. Does checklist need contacts access? No. What is cold start? First uncached launch. Why touch tests? Diverse devices.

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

**Next:** [MOB02](MOB02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://web.dev/learn/pwa/

**Editorial QA:** Written materials have not been assessed with independent new learners or certified as deployment-ready.

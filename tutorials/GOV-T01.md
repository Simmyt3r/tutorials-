# GOV-T01: Penpot: Prototype an Accessible Public-Service Form

**Module ID:** GOV-T01  
**Track:** GOV civic-technology tool lab · L4  
**Prerequisites:** [GOV02](GOV02.md), [GOV01](GOV01.md), [F08](F08.md)  
**Tool:** Penpot design workspace via penpot.app or approved institutional installation; browser access/account restrictions apply.  
**Outcome:** Design, test or simulate an accessible beginner-friendly artefact with honest evidence.  
**Time:** 3–5 hours  
**Status:** Authored Markdown; independent novice and platform-specific execution pending.  
**Ethics:** Invented examples only, no actual people or public service. Check usage rights.

## 1. Everyday task and finished example

Start from what a person needs to do, not from an overwhelming software menu. Finished result is a portable, clear demonstration with traceable source and conditions.

## 2. Process diagram

~~~mermaid
flowchart LR
 A[Make welcome screen]-->B[Create form board]
 B-->C[Add validation state]
 C-->D[Connect confirmation screen]
 D-->E[Audit navigation and privacy]
~~~

**Text description:** Establish purpose, create and connect components, check usability, export if supported and document what was actually tested.

## 3. New vocabulary

**Layout** is the arrangement of content. **Control** is a user-interactive interface element. **Validation** means testing rules against input. **Mock** is a non-live practice design. **Export** creates an independent deliverable, which still needs checking.

## 4. Follow-along software or design exercise

1. Open an approved Penpot workspace. Create a file named Fictional Library Card Demo. Do not enter real identities or assume a prototype grants access to an official service.
2. Create a mobile-sized board such as 390×844 pixels. Add a large heading, plain eligibility, Start action and Get Help route. Establish heading/body/button hierarchy.
3. Add a second board called Application with two labelled fictional fields: practice_code and branch_code. Place labels above controls and write examples. Define an error reading Enter a practice code without relying on red borders only.
4. Add Review board with a readable summary and Edit action. Add Confirmation board with the fictional result LAB-001 and a Track Status link to a sample state message.
5. Use the Penpot prototype interaction panel to connect Start -> Application -> Review -> Confirmation. UI features vary with version and account; if a feature is missing, label that interaction as paper-only rather than pretending it ran.
6. Try navigating the prototype from the first board. Check visual reading order, colour contrast, font size and noncolour state labels. A visual prototype cannot prove keyboard/screen-reader behavior without actual assistive tests.
7. Provide an assisted paper application pathway producing the same invented reference. Export/share only under allowed settings and remove real collaborator emails from screenshots.
8. Log which boards were created and which interactions were actually observed, with version/platform used.

## 5. Guided repeated task

Change branch_code to an invalid value and design an error state preserving the practice_code. Verify a back/edit action.

## 6. Independent assignment

Create four screens for an imaginary library-service request, with correct labels, form review, sample tracking reference, two validation errors and a desk alternative.

**Deliver:** Source files or equivalent paper work, answer/expected output, executed-versus-simulated evidence, accessibility notes and privacy explanation.

## 7. Model solution and verification

A complete prototype allows movement between the four boards with clearly fictional data, visible error help, privacy note and transparent limits; no actual application is submitted.

## 8. Common mistakes and recovery

Missing interaction -> check target board; real applicant data -> replace; no permission -> paper model; font too small -> improve typography; screen-only success -> mark assistive tests pending.

## 9. Five knowledge checks and answers

Board is? Design area. Is prototype live service? No. Why inline error text? Usability/accessibility. Can it verify legal eligibility? No. Why alternate desk route? Inclusion.

## 10. Assessment (30 points)

| Criterion | Points |
| --- | ---: |
| Defines task and terminology | 5 |
| Guided practice or labelled simulation | 5 |
| Different-data independent attempt | 5 |
| Checkable correct output | 5 |
| Mistake recovery | 5 |
| Privacy, accessibility and communication | 5 |
| **Total** | **30** |

Suggested written mastery 24/30, but a paper simulation cannot certify hands-on software proficiency.

## 11. Offline and inclusive route

Use an annotated paper flow, describe all visuals in words, avoid reliance on colours alone, and allow low-bandwidth or assisted participation. Record which actual tools were not available.

## 12. Continue learning

**Next:** [GOV-T02](GOV-T02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://help.penpot.app/

**Verification boundary:** Actual service authority, software execution and novice user-test evidence are not implied by an authored tutorial.

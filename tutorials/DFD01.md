# DFD01: Understanding and Drawing a Level 1 Data Flow Diagram

**Track:** Software development → systems analysis and design  
**Module ID:** DFD01  
**Level:** Beginner-to-intermediate systems analysis (accessible from the general technology foundation)  
**Estimated learning time:** 90–150 minutes, plus independent practice  
**Prerequisites:** Recommended F01 (breaking down problems), F05 (input–process–output), F09 (understanding users). Learners may follow the introductory examples without these modules.  
**Software:** Paper and pencil **or** diagrams.net; Mermaid text editor is optional.  
**Cost:** Free. **Offline alternative:** pencil, paper and a printed example.  
**Status:** Published as a complete *written tutorial*; hands-on novice classroom verification and external software screenshot testing have not yet been recorded.  
**Last documentation review:** 2026-10-16

> **You will learn how to draw and explain a Level 1 Data Flow Diagram (DFD) for the Tutorials learning system.** No coding knowledge is required. We will begin with a small shop example, work through the full teaching-platform example, and then practise alone.

## Learning outcomes

By the end, you should be able to:

1. Explain the meaning of **data flow** with an everyday example.
2. Distinguish an **external entity**, **process**, **data store** and **data flow**.
3. Explain the difference between **Level 0** and **Level 1** DFDs.
4. Decompose one system into numbered processes without inventing or losing its external inputs and outputs.
5. Draw a Level 1 DFD, label all arrows with meaningful data, and write a short data dictionary.
6. Find and correct common DFD mistakes.
7. Explain how a Level 1 DFD describes information movement, **not the exact order of programming instructions**.
8. Use diagrams.net or Mermaid to document and revise a diagram.

## 1. Start with a familiar example

Imagine a shopkeeper who records sales in an exercise book:

- A customer tells the shopkeeper the items they want.
- The shopkeeper checks item prices and records the sale.
- The sales book stores the record.
- The customer receives a receipt.

Notice what moves: **item requests, price information, sale records and receipts**. These are pieces of *data*.

A DFD is a picture of **where those pieces of information come from, how they are processed, where they are kept and where they go**.

A DFD is *not* a physical map of wires, a screen design or the exact sequence of a person's footsteps.

### Tiny shop DFD

~~~mermaid
flowchart LR
    C["External entity: Customer"]
    P(("Process: Record sale"))
    D[("Data store: Sales records")]
    C -->|"Requested items"| P
    P -->|"Sale record"| D
    D -->|"Relevant recorded prices / sale data"| P
    P -->|"Receipt details"| C
~~~

**Read the diagram in words:** The customer provides requested items. The sale-recording process uses stored sale/price information where relevant, saves a sale record and returns receipt details.

**Pause and practise:** Which part is the customer? Which part changes the information? Which part remembers it?

> **Accuracy note:** A real shop might use a separate Product & Price Catalog store. We have intentionally simplified this first example; do not invent a product-pricing process when all you need to learn is the four DFD elements.

## 2. Learn the four DFD symbols

| Symbol / element | Typical drawing | Meaning | Tutorials example |
| --- | --- | --- | --- |
| External entity | Rectangle | Person or system **outside** the modeled system boundary that exchanges data with it | Learner, Tutor, Curriculum Author, Practice Tool |
| Process | Circle, rounded rectangle or numbered process box | Activity that **transforms, checks or prepares** data | Assess learner, select path, evaluate work |
| Data store | Open-ended parallel lines or labeled store | A place information is **kept and retrieved** | Module registry, learner progress, lesson library |
| Data flow | Directed arrow with a **noun-based label** | Information sent from one element to another | Entry demonstration, next module, feedback |

This tutorial's Mermaid diagrams approximate standard DFD symbols because Mermaid is primarily a general flowchart tool. When using a specialist DFD notation (Yourdon/DeMarco or Gane–Sarson), use the corresponding conventional shapes consistently.

**Important:** A data flow is the *data itself*, not a command such as “click here,” “run the function” or “open the screen.”

### Common arrows and why they matter

- **Entity → Process:** A learner submits an exercise.
- **Process → Entity:** The system returns feedback.
- **Process → Data store:** An assessment records a result.
- **Data store → Process:** The route selector reads prerequisites.
- **Process → Process:** A validated module ID goes from the selector to the lesson-delivery process.

**Do not draw direct arrows from an external entity to a data store, between two data stores, or between two external entities *inside this system's DFD*.** Show the system process that receives, transforms, writes or reads the information.

## 3. Context diagram versus Level 1 DFD

Different books use the phrase “Level 0” differently. Here we use:

- **Context / Level 0:** The whole Tutorials learning service is drawn as **one process**, P0.
- **Level 1:** The single process P0 is expanded into its **major internal processes**, numbered 1–7.
- **Level 2:** One Level 1 process, such as assessment process 5, is expanded into smaller steps.

This naming follows the existing [Tutorial Graph](../tutorial%20graph.md). Some sources call the single-process context diagram separate from Level 0. When submitting academic work, follow the convention your lecturer specifies and state it clearly.

### The context-level view: one big system

~~~mermaid
flowchart LR
    L["Learner"]
    T["Tutor / Assessor"]
    A["Curriculum Author / Reviewer"]
    X["Practice Software / Lab"]
    P0(("P0: Tutorials Learning Service"))
    L -->|"Learning goals, entry skills, practice submissions"| P0
    P0 -->|"Learning path, lessons, feedback, completion summary"| L
    T -->|"Coaching and assessment evidence"| P0
    P0 -->|"Review tasks and learner support information"| T
    A -->|"Draft lessons and proposed curriculum changes"| P0
    P0 -->|"Review findings and required fixes"| A
    P0 -->|"Safe practice inputs and exercise instructions"| X
    X -->|"Practice outputs, errors and files"| P0
~~~

**What can you tell from this view?** You can see the boundary of the system and the information that crosses it. But you cannot yet see *how* learners receive lessons or how evidence is assessed.

### Why we need Level 1

We want to answer seven practical questions:

1. How do we discover what a learner already knows?
2. How do we select a valid learning path from the curriculum graph?
3. How is a concept lesson and tool-specific practice delivered?
4. How is practical work collected?
5. How is performance checked and a struggling learner helped?
6. How does an author review and publish updated tutorials?
7. How do we produce a portfolio and an honest completion summary?

These seven questions become seven processes in our Level 1 model.

## 4. Identify the external entities first

**System boundary:** We are modeling the *learning service*, **not claiming that a running LMS already exists**. The repository currently stores curriculum planning and Markdown lessons. The learner-progress database, automated assessment and credential workflow shown below are conceptual design components.

| Entity | Data it sends into the learning service | Data it receives |
| --- | --- | --- |
| **Learner** | Learning goals, initial skill demonstrations, project work, explanations | Lessons, pathway, feedback, portfolio summary |
| **Tutor / Assessor** | Observations, coaching notes, assessment judgement | Work needing review, support requests |
| **Curriculum Author / Reviewer** | Draft modules, changes, review approvals | Content-validation findings, revision requests |
| **Practice Software / Lab** | Example outputs, files, errors from safe learner exercises | Exercise data and instructions |

**Exercise 1:** Is a teacher automatically a “data store”? **No.** A teacher is a human external entity when outside the system boundary; the records of their assessments are kept in a data store.

## 5. List the seven internal processes

Each process must have at least one meaningful incoming flow and one meaningful outgoing flow.

| Process ID | Process name | Input | What it does conceptually | Output |
| --- | --- | --- | --- | --- |
| **1.0** | Diagnose learner entry | Goals and starting demonstrations | Records observed skills and access needs | Entry assessment record |
| **2.0** | Validate and select path | Demonstrated skills and curriculum prerequisites | Finds a next eligible node; suggests recovery when blocked | Approved module selection |
| **3.0** | Deliver a lesson | Approved module and reviewed content | Presents concept, practice tool guidance and soft-skill opportunity | Lesson and lab instructions |
| **4.0** | Capture practice evidence | Learner submission and lab output | Associates artifacts and errors with the task | Assessment evidence |
| **5.0** | Assess and support | Evidence, rubric and tutor observations | Evaluates mastery and identifies missing prerequisite | Feedback, mastery decision, recovery recommendation |
| **6.0** | Review and publish curriculum | Author proposals, review evidence | Checks IDs, prerequisites, lesson accuracy and accessibility | Updated curriculum and lesson records |
| **7.0** | Compile verified portfolio | Mastery history and approved project evidence | Summarizes completed work without overstating qualifications | Portfolio and truthful completion record |

A process **changes the meaning, status, form or usefulness** of data. “Store files” by itself is a store, not a sensible Level 1 process.

## 6. Identify the five data stores

These are **logical stores**. They need not be actual SQL databases or separate servers.

| ID | Name | What it contains | Main writer / reader |
| --- | --- | --- | --- |
| **D1** | Module & prerequisite registry | Module IDs, prerequisite links, status, level, alternatives | P6 writes; P2 reads |
| **D2** | Reviewed lesson library | Lesson Markdown, images, sample files, tool instructions | P6 writes; P3 reads |
| **D3** | Learner progress & evidence index | Entry observations, mastered nodes, attempts and evidence links | P1/P5 write; P2/P7 read |
| **D4** | Rubrics & assessment decisions | Criteria, evaluator notes, decisions, needed changes | P5 writes decisions and reads rubric; P6 reads appropriately de-identified feedback |
| **D5** | Portfolio & completion records | Approved artifacts and completion summaries | P7 writes |

**Privacy:** Real deployment requires controlled access, retention policies, minimum necessary personal information and consent for peer review. Learner progress must not be made public by default.

## 7. Build the complete Level 1 DFD

Read the following diagram left to right where possible. Each arrow has a label describing **information**, not an action.

~~~mermaid
flowchart TB
    Learner["External: Learner"]
    Tutor["External: Tutor / Assessor"]
    Author["External: Curriculum Author / Reviewer"]
    Lab["External: Practice Software / Lab"]

    P1(("1.0 Diagnose entry"))
    P2(("2.0 Select valid learning path"))
    P3(("3.0 Deliver reviewed lesson"))
    P4(("4.0 Capture exercise evidence"))
    P5(("5.0 Assess and support"))
    P6(("6.0 Review and publish"))
    P7(("7.0 Compile portfolio"))

    D1[("D1: Module registry")]
    D2[("D2: Lesson library")]
    D3[("D3: Progress records")]
    D4[("D4: Assessment rubrics and decisions")]
    D5[("D5: Portfolio records")]

    Learner -->|"Goals and initial demonstration"| P1
    P1 -->|"Initial capability record"| D3
    D3 -->|"Demonstrated prior competencies"| P2
    D1 -->|"Prerequisites and available nodes"| P2
    P2 -->|"Eligible learning route"| Learner
    P2 -->|"Next eligible module ID"| P3
    D2 -->|"Reviewed concepts, lab guide and sample data"| P3
    P3 -->|"Accessible lesson and instructions"| Learner
    P3 -->|"Safe exercise inputs"| Lab

    Learner -->|"Project submission and explanation"| P4
    Lab -->|"Files, output and errors"| P4
    P4 -->|"Artifact and observed skill evidence"| P5
    D4 -->|"Skill-specific criteria"| P5
    Tutor -->|"Observations and coaching evidence"| P5
    P5 -->|"Feedback and recovery recommendation"| Learner
    P5 -->|"Mastery or retry record"| D3
    P5 -->|"Assessment rationale and decision"| D4
    P5 -->|"Approved project evidence"| P7
    D3 -->|"Verified completion history"| P7
    P7 -->|"Portfolio and completion summary"| Learner
    P7 -->|"Verified portfolio record"| D5

    Author -->|"Drafts, prerequisite proposals, review decisions"| P6
    D1 -->|"Existing IDs and dependency edges"| P6
    D2 -->|"Existing lessons for quality review"| P6
    D4 -->|"De-identified learning issues"| P6
    P6 -->|"Validated modules and edges"| D1
    P6 -->|"Reviewed lessons and software guides"| D2
    P6 -->|"Validation findings and revision requests"| Author
    P5 -->|"Cases needing human review"| Tutor
~~~

### Text-only walkthrough (if the diagram does not render)

1. The learner provides **goals and a starting demonstration** to process 1.0; it writes a capability record to D3.
2. Process 2.0 reads the learner's demonstrated skills from D3 and prerequisite rules from D1; it sends an eligible learning route to the learner and chooses a next module for lesson delivery.
3. Process 3.0 reads the lesson content from D2; it sends the learner instructions and sends safe exercise inputs to a practice lab.
4. The learner submits their work to process 4.0. The lab sends its outputs and errors to the same process.
5. Process 4.0 sends evidence to process 5.0, which reads rubric criteria from D4 and accepts tutor observations.
6. Process 5.0 provides feedback to the learner, stores the mastery decision in D3/D4, requests tutor review when needed and sends **approved** evidence to process 7.0.
7. Process 7.0 uses verified achievements and approved artifacts to assemble and store a truthful portfolio.
8. Meanwhile, process 6.0 accepts curriculum-author changes, reads the current registry, lesson library and de-identified quality signals, publishes validated records and returns review findings.

**Notice:** A diagram is not a timeline. Several flows can occur at different times. That is precisely why we use a DFD instead of pretending a flowchart and a DFD are the same thing.

## 8. Learn diagram balancing

**Balancing** means that the data crossing the system boundary in the context view is still accounted for in the expanded Level 1 view. Processes and internal stores may be added, but the expansion should **not silently lose or invent meaningful external exchanges**.

| Context exchange | How it is represented at Level 1 |
| --- | --- |
| Learner sends goals and starting skills | Learner → 1.0 |
| Learner sends practice or project submissions | Learner → 4.0 |
| Learner receives path and lessons | 2.0 chooses path → 3.0 → Learner (lesson and path embodied in the delivered module) |
| Learner receives feedback and summary | 5.0 → Learner; 7.0 → Learner |
| Tutor sends coaching and assessment evidence | Tutor → 5.0 |
| Tutor receives tasks needing review | 5.0 → Tutor |
| Author sends draft content and changes | Author → 6.0 |
| Author receives validation feedback | 6.0 → Author |
| Tool receives practice inputs | 3.0 → Lab |
| Tool sends outputs and errors | Lab → 4.0 |

**Design refinement for precise balancing:** The full Level 1 drawing explicitly sends an **Eligible learning route** from process 2.0 to the Learner. This should not be silently bundled into lesson delivery because the context-level diagram independently promises a learning path. The fragment below isolates the route decision so you can see this correspondence clearly.

### Improved balancing diagram fragment

~~~mermaid
flowchart LR
    D1[("D1: Prerequisites")] -->|"Eligible module rules"| P2(("2.0 Select path"))
    D3[("D3: Demonstrated skills")] -->|"Mastered nodes"| P2
    P2 -->|"Eligible learning route"| L["Learner"]
    P2 -->|"Next module ID"| P3(("3.0 Deliver lesson"))
    D2[("D2: Reviewed lessons")] -->|"Lesson and assets"| P3
    P3 -->|"Learning materials"| L
~~~

**Checklist:**
- Every external flow on the context diagram has a corresponding Level 1 input or output.
- The direction of each flow is consistent.
- No internal D1–D5 store unexpectedly appears as an external stakeholder.
- No Level 1 process claims unprovided information or outputs without sufficient incoming data (a “miracle”).
- No process receives information but produces nothing meaningful (a “black hole”).
- The design has no store-to-store or entity-to-store shortcut.

## 9. Draw the diagram yourself, using software or paper

### Option A: diagrams.net (recommended for visual beginners)

The diagrams.net editor is available at https://app.diagrams.net/ when accessible. Its interface may change; these are outcome-based steps rather than guarantees about the exact position of every menu.

1. Start a blank diagram. Choose **local/device storage** where supported so a first-time learner does not need a third-party cloud account.
2. Add **four rectangles** along the outer edges, labelled Learner, Tutor / Assessor, Curriculum Author / Reviewer and Practice Software / Lab.
3. Add **seven circles or rounded process boxes** inside the system, labelled 1.0 through 7.0 using the names in Section 5.
4. Add **five datastore shapes** labelled D1–D5 using Section 6. Keep them visually distinct from process boxes.
5. Draw the arrows from the table in Section 8 and the complete diagram in Section 7. Do not connect stores directly to learners.
6. **Label each arrow** with data. Example: “Mastery decision,” not “Run assessment.”
7. Check arrow direction by reading each one aloud: “D1 provides prerequisites to process 2.0.”
8. Avoid unnecessary crossed connectors by moving shapes and giving the drawing more space.
9. Add a title, diagram level, version/date and author to the exported document.
10. Save your **editable source file** and export an image or PDF with legible labels; reopen the file to verify it is not corrupt.
11. Test understanding: without looking at the finished example, identify where “an AI tool practice error” enters and where “tutor feedback” goes.

If you cannot use diagrams.net, draw the same shapes and arrows on paper. A correctly labelled and explained paper diagram **fully meets** this lesson's learning outcome.

### Option B: Mermaid inside a Markdown file

Mermaid is a **text-based diagram language**. On GitHub, an appropriately fenced Mermaid block can render a diagram from the text. For basic DFD teaching, its flowchart symbols are an approximation, not a specialized DFD stencil.

Create a Markdown file and type:

~~~mermaid
flowchart LR
    L["Learner"]
    P(("1.0 Assess starting skills"))
    D[("D3: Progress")]
    L -->|"Starting demonstration"| P
    P -->|"Recorded capability"| D
~~~

This is only a **partial Level 1 illustration**. To complete your assignment, add all required processes, stores, entities and flows or adapt the full diagram in Section 7.

#### Common beginner troubleshooting

| Problem | Likely reason | Correction |
| --- | --- | --- |
| The diagram displays as text | Mermaid rendering not supported in the viewer | View in a compatible Markdown preview or use diagrams.net |
| A box has no label | A shape or arrow was left unnamed | Add a meaningful noun or verb phrase according to element type |
| Text is unreadable | Too much detail in one view | Use larger canvas, better spacing or separate Level 2 diagram |
| Many crossed arrows | Unplanned shape layout | Group related processes and stores; preserve flows |
| Wrong arrow direction | Writer and reader have been mixed up | Read the relation aloud to decide who sends the data |
| A cloud account is required | Storage option selected needs sign-in | Choose local export, paper or an available offline editor |

## 10. Data dictionary: describe the information on each arrow

A **data dictionary** is a table that explains what each important data item means. This makes the diagram useful to another designer, tutor or developer.

| Data flow / record | Example structure (illustrative) | Source → destination | Privacy note |
| --- | --- | --- | --- |
| **Entry demonstration** | Learner alias, attempted task ID, observed result | Learner → P1 | Avoid unnecessary identity details |
| **Module eligibility** | Module ID, unmet prerequisites, accessible alternatives | D1/D3 → P2 | No sensitive details needed for a public curriculum |
| **Practice submission** | Task ID, artifact link or uploaded file, learner explanation | Learner → P4 | Do not collect passwords or real client records |
| **Lab output** | Task ID, simulated output, error message | Lab → P4 | Scrub accidental tokens and sensitive values |
| **Mastery decision** | Module ID, evidence reference, rubric level, review note | P5 → D3/D4 | Restrict to authorized learner/tutors |
| **Reviewed tutorial** | Stable ID, title, prerequisites, Markdown path, status, review date | P6 → D1/D2 | Repository content may be public; not learner-specific |
| **Portfolio entry** | Project title, reviewed artifact, method, limitations, approvals | P7 → D5 | Publish only with learner permission |

**Example of a field-level definition:**

- Name: **module_id**
- Meaning: Stable reference to a curriculum module, such as F05 or AIA-T01.
- Type: Short text/string.
- Requirement: Must match an existing, approved node in the curriculum registry.
- Example: F05.
- Not the same as: a person's username or a numerical grade.

The data dictionary is part of the deliverable, not decoration. It stops the diagram from becoming a collection of fashionable arrows that nobody can implement.

## 11. Follow one learner's information through the system

Meet **Learner A**, a fictional beginner. Do not use real personal data here.

**Scenario:** Learner A can type and open files, but struggles with spreadsheets and has not yet practised polite feedback in group work.

1. **P1 (diagnose):** Learner A demonstrates opening a file. D3 records this skill as demonstrated.
2. **P2 (route):** D1 shows that a spreadsheet lesson requires basic file confidence; D3 confirms that prerequisite. P2 selects ICT-T10.
3. **P3 (deliver):** D2 provides the spreadsheet lesson. Learner A gets a sample five-item stock list and a communication exercise.
4. **P4 (capture):** Learner A completes a budget and submits the output; the lab (if one was used) supplies any generated errors.
5. **P5 (assess):** The tutor uses a rubric. The learner's calculations are correct but one total formula was typed manually instead of being calculated. P5 records a needs-practice result, provides feedback and identifies the exact formula subskill.
6. **Recovery loop:** Learner A revisits the formula mini-lesson, attempts a **different** budget and resubmits.
7. **P5 (reassess):** The independent variation now works. The module is marked demonstrated in D3. A relevant soft-skill observation can be documented separately using the appropriate rubric.
8. **P7 (portfolio):** Only the reviewed work enters the learner's portfolio. The completion summary claims spreadsheet competence at the demonstrated level, not “certified data scientist.”
9. **P6 (curriculum review):** If multiple learners consistently misunderstand the formula explanation, the authors receive **de-identified** evidence and improve the guide.

**Question:** Why does the system store the first attempt even though it was not passed? Because the evidence of the problem helps with targeted support and shows improvement.

## 12. Distinguish a DFD from nearby diagrams

| Diagram | It mainly answers... | Example |
| --- | --- | --- |
| **Data Flow Diagram** | What data moves between actors, processes and stores? | Learner submission → assessment → mastery record |
| **Flowchart** | What decision or instruction happens next? | If score meets criterion, proceed; otherwise retry |
| **Use case diagram** | What goals do actors have with the system? | Learner wants to submit assignment |
| **ER diagram** | How are stored records related? | Learner has many submissions; module has many lessons |
| **Architecture diagram** | Which actual technologies/components run the solution? | Browser, API, database, file storage |

A DFD is especially useful **before** software implementation because it can be discussed without choosing whether the application uses PHP, Flask, React, PostgreSQL or another stack.

## 13. Common mistakes and corrected thinking

| Mistake | Why it is wrong | Better approach |
| --- | --- | --- |
| Draw only seven boxes without input/output labels | We cannot tell what information moves | Label every arrow with specific data |
| Put a real database technology in every data store | Logical flow is being confused with implementation | Name stores by the information they hold |
| Connect Learner directly to D3 | No receiving/validation process is shown | Learner → P1/P4 → appropriate store |
| Use “Click Login Button” as data-flow text | This is an interface action, not transferred data | Use “Login credentials” in a suitable system model |
| Make all arrows point in one direction | Real systems have returns, reads and responses | Show necessary two-way exchanges as separate arrows |
| Add a “Send Email” box with no input | A process needs data to perform its output | Give it content, recipient and conditions |
| Draw code execution order in a DFD | This is a flowchart concern | Model information transformation and storage |
| Forget the external author/tutor | The model is missing meaningful interactions | Balance it against the context diagram |
| Treat every tool as a stored dataset | A lab or third-party tool may be external | Choose boundary deliberately and explain it |
| Confuse a diagram with a working application | A planned information flow is not implemented code | State what exists versus what is proposed |

## 14. Guided exercise: restore a missing data flow

**Scenario:** A classmate copied our Level 1 drawing but accidentally **left out the arrow giving the learner their eligible route**. Compare that incomplete copy with Section 7 and restore the missing exchange.

**Your task:**

1. Identify which process knows that information.
2. Draw the missing, appropriately labelled outgoing data flow to the learner on the classmate's incomplete copy.
3. Explain why D1 and D3 still remain internal stores.
4. Verify that the corrected Level 1 diagram corresponds with the context-level promise of a “learning path.”

**Guided solution:**
- Process **2.0** chooses the eligible route.
- Add **P2 → Learner**, labelled “Eligible learning route.”
- D1 stores prerequisites and D3 stores demonstrated competencies. Neither sends raw records directly to the learner in this model.
- This is a cleaner one-to-one match with the context-level output.

## 15. Independent practice assignment

### Case study: Community skills training centre

A community centre accepts learners, assesses prior ICT skills, offers one-on-one software lessons, accepts exercise files, provides tutor feedback, records completed skills, and publishes **reviewed** teaching material.

**Build a new Level 1 DFD on a blank sheet or canvas** without copying the sample diagram exactly.

**Requirements:**

1. Draw the context diagram first with a clear system boundary.
2. Identify at least **three external entities** and explain why each is outside.
3. Include **five to seven named, numbered processes** (each with incoming and outgoing data).
4. Include at least **three logical data stores**.
5. Label at least **12 data flows** with clear descriptions.
6. Demonstrate one process reading prerequisites and another recording an assessed result.
7. Include a tutor-feedback path and a lesson-authoring/review path.
8. Provide a five-row data dictionary.
9. Write five sentences explaining what the system **does not model**.
10. Verify Level 0/Level 1 balancing with a two-column mapping table.

**Required submission:** A source diagram (editable or paper photograph), an image/PDF export when possible, a data dictionary and a short 150–300 word explanation. No running website or database is necessary.

### Optional extension: choose your own project

Adapt the method to a **digital café**, **clinic appointment system using only fictional records**, **shop inventory**, or **community learning centre**. Preserve the context-to-Level-1 balance and avoid collecting real personal data.

## 16. Assessment rubric (20 points)

| Criterion | Maximum points | Meets the expectation when... |
| --- | ---: | --- |
| Correct external entities and boundary | 3 | Actors and information exchanges are appropriate |
| Numbered processes with real transformations | 4 | Processes 1–n have meaningful inputs and outputs |
| Data stores and permitted connections | 3 | Stores contain logical data and connect through processes |
| Meaningful, directed and labelled data flows | 4 | No major information exchanges are missing or reversed |
| Context/Level 1 balancing | 3 | Every meaningful external exchange is accounted for |
| Readability, data dictionary and explanation | 3 | Another learner can understand and verify the drawing |
| **Total** | **20** | **Suggested mastery threshold: 16/20**, with **no serious boundary or privacy error** |

Scores provide **feedback**, not proof of career-ready systems engineering. Learners should revise failed criteria and retry with a fresh scenario. A novice who reaches the outcome on paper earns the same content mastery as someone who used specialist drawing software.

### Quick self-check

Before finishing, try to answer aloud:

- Is “Learner” a process, store or external entity?
- Why does “Assessment result” belong on an arrow, not in the label of a generic process?
- Where is the prerequisite list stored?
- How does the practice tool's error reach the tutor?
- Which process can recommend a recovery lesson?
- What additional information would be necessary before implementing this design in real software?

### Self-check answers

1. **External entity.**
2. It names the information transferred, while the process name identifies the transformation that produced it.
3. In **D1**, the curriculum registry.
4. **Lab → P4 → P5**, with P5 producing tutor review cases and feedback.
5. **P5**, using assessment evidence and required prerequisite information.
6. Requirements for authorization, privacy, data structures, persistence, interface behaviour, error handling and actual technology choices.

## 17. Terms to remember

| Term | Beginner explanation |
| --- | --- |
| **System boundary** | What we are deciding is “inside” versus “outside” the subject of our diagram |
| **Decomposition** | Breaking one large process into smaller meaningful processes |
| **Balancing** | Making sure external data entering/leaving the big-picture diagram is accounted for at the detailed level |
| **Process** | Something that changes, checks, combines or prepares information |
| **Data store** | The place a logical record is kept for future use |
| **External entity** | A sender or recipient outside the system boundary |
| **Data dictionary** | A written explanation of what each important record or flow means |
| **Black hole** | A process with inputs but no meaningful outputs |
| **Miracle** | A process that produces information without the necessary input |
| **Recovery loop** | A learner returns to a missing subskill, practises differently and tries again |

## 18. Tutor notes and accessibility alternatives

**For tutors:** Start with the shop example on a whiteboard. Let learners place paper cards for Customer, Sale Process and Sales Book. Ask them to move slips of paper labelled “Order” and “Receipt” between cards. Only afterwards introduce P1–P7 and D1–D5.

**For learners who struggle with abstraction:**

1. Print the context diagram and ask them to identify who talks to the system.
2. Give them the seven process labels as cut-out cards.
3. Let them arrange the cards and arrows physically.
4. Introduce data stores once they can distinguish a person from a stored record.
5. Use the text-only walkthrough before asking them to create their own Level 1 diagram.
6. Allow typed, spoken, signed, visual or assisted explanation in accordance with the assessed skill.

**Low bandwidth:** All substantive explanations, examples and solutions are embedded in this Markdown file. No external videos or paid software are required. The diagrams may be redrawn by hand if Mermaid cannot render.

## 19. Further reading and the next step

- [Tutorial Graph: curriculum and DFD specification](../tutorial%20graph.md)
- [diagrams.net drawing editor](https://app.diagrams.net/)
- [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html)
- [Mermaid on GitHub Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)

**Next conceptual lesson:** [DFD02](DFD02.md): Level 2 DFD, decomposing process 5.0 into observation, comparison with rubrics, feedback, recovery and verified mastery. Its written tutorial exists; hands-on novice and diagram-rendering validation remain pending.

---

### Completion checklist for this tutorial

- [ ] I can name and explain the four DFD elements.
- [ ] I can explain the context versus Level 1 view.
- [ ] I can draw the complete 1.0–7.0 learning-service diagram.
- [ ] I can trace input and output arrows for each actor.
- [ ] I can explain why D1–D5 are internal records.
- [ ] I can balance the context and detailed diagram.
- [ ] I can produce a data dictionary.
- [ ] I completed the independent exercise and revised any mistakes.
- [ ] I can describe one DFD limitation without confusing it with a flowchart.

**This file is educational documentation, not evidence that the LMS processes or data stores already exist as working software.**

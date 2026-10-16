# DFD02: Draw a Level 2 DFD for Assessment, Feedback and Learner Recovery

**Module:** DFD02  
**Learning track:** Systems analysis and software development  
**Level:** Beginner-to-intermediate  
**Prerequisite:** [DFD01: Level 1 DFD](DFD01.md) (especially external entities, processes, stores and balancing)  
**Estimated study time:** 2–3 hours, plus an independent drawing task  
**Tools:** Paper and pencil; optional [diagrams.net](https://app.diagrams.net/) or Mermaid-enabled Markdown viewer  
**Cost:** Free; no account or internet required for the paper pathway  
**Format:** Markdown tutorial with annotated Mermaid diagrams and complete text descriptions  
**Document status:** Written tutorial available; independent novice teaching and live tool walkthrough not yet verified  
**Documentation date:** 2026-10-16

> **Goal:** Break one large assessment process from our Level 1 diagram into small, understandable processes without losing any information entering or leaving it. By the end you will draw your own balanced **Level 2 data flow diagram**.

## 1. What is the point of Level 2?

Imagine a teacher saying, “I marked the learner's work.” That sentence hides many smaller tasks: accepting the submission, comparing it with a marking guide, identifying mistakes, giving feedback, recording the result and deciding what evidence is ready for a portfolio.

A Level 1 DFD is like naming the department **Assessment and Support**. A Level 2 DFD is like opening that department and seeing the actual *information-processing jobs*.

It does **not** tell you the order in which buttons must be clicked. It tells you **what data each activity needs and produces**.

### Learning outcomes

After this lesson you should be able to:

1. Choose one Level 1 process for further decomposition.
2. Extract its **incoming and outgoing boundary flows** before drawing any children.
3. Create numbered Level 2 subprocesses (5.1, 5.2, etc.).
4. Show relevant data exchanges between subprocesses and their outside neighbours.
5. Trace a successful submission and a submission needing extra practice.
6. Test parent–child **balancing**, locate common mistakes and fix them.
7. Draw a Level 2 DFD on paper or in diagrams.net/Mermaid.
8. Write a data dictionary, independent case-study diagram and short explanation.

## 2. Revise four basic elements

| Element | Question to ask | Notation used here | Example |
| --- | --- | --- | --- |
| External entity or neighbouring outside process | Who provides or receives information outside the decomposed process? | Rectangle | Tutor; Level 1 process 4.0 |
| Process | What transforms or evaluates information? | Numbered rounded node | 5.3: Evaluate evidence |
| Data store | Where are records kept for later retrieval? | Cylinder approximation in Mermaid | D3: Learner progress |
| Data flow | What information moves, in which direction? | Named arrow | Rubric criteria; mastery record |

**Important distinction:** In a Level 2 diagram for process 5.0, process **4.0** and process **7.0** are *outside the decomposed process* even though they remain internal processes of the whole learning system. Their boundaries act as interfaces to 5.0. They are not new real-world people.

### Practical warm-up

Look at the statement:

“A learner uploads a budget. A tutor checks whether the learner calculated totals correctly. The tutor explains any errors and records the outcome.”

Ask four questions: Who supplies the work? What does the assessor read? What data is produced? What gets stored?

**Expected reasoning:** The learner supplies work through submission handling; the assessment reads work and criteria; feedback and a decision are produced; the attempt or mastery result is recorded.

## 3. Start with the exact parent: process 5.0

In [DFD01](DFD01.md), our Level 1 model contains:

~~~mermaid
flowchart LR
    P4(("4.0 Capture exercise evidence"))
    P5(("5.0 Assess and support"))
    Tutor["Tutor / Assessor"]
    D4[("D4: Rubrics + assessment decisions")]
    D3[("D3: Learner progress")]
    Learner["Learner"]
    P7(("7.0 Compile portfolio"))

    P4 -->|"Artifact and observed skill evidence"| P5
    D4 -->|"Skill-specific criteria"| P5
    Tutor -->|"Observations and coaching evidence"| P5
    P5 -->|"Feedback and recovery recommendation"| Learner
    P5 -->|"Mastery or retry record"| D3
    P5 -->|"Assessment rationale and decision"| D4
    P5 -->|"Approved project evidence"| P7
    P5 -->|"Cases needing human review"| Tutor
~~~

**Text alternative:** Process 5.0 receives evidence from 4.0, criteria from store D4, and tutor observations. It sends feedback to the learner, progress results to D3, an assessment rationale to D4, approved evidence to 7.0, and human-review cases back to the tutor.

This is the **parent contract**. We must preserve these eight external exchanges (three inputs and five outputs) when expanding 5.0.

### The boundary-flow inventory

| # | Direction relative to 5.0 | Parent data flow | Supplier or recipient |
| --- | --- | --- | --- |
| IN1 | In | Artifact and observed skill evidence | P4 → 5.0 |
| IN2 | In | Skill-specific criteria | D4 → 5.0 |
| IN3 | In | Observations and coaching evidence | Tutor → 5.0 |
| OUT1 | Out | Feedback and recovery recommendation | 5.0 → Learner |
| OUT2 | Out | Mastery or retry record | 5.0 → D3 |
| OUT3 | Out | Assessment rationale and decision | 5.0 → D4 |
| OUT4 | Out | Approved project evidence | 5.0 → P7 |
| OUT5 | Out | Cases needing human review | 5.0 → Tutor |

**Stop here before drawing.** Copy this table into your notebook. If one boundary flow disappears in the child diagram, the expansion is not balanced.

## 4. Identify internal assessment jobs

We need seven manageable subprocesses. The numbers use a decimal structure because they are children of **5.0**.

| ID | Process | Data consumed | Data produced |
| --- | --- | --- | --- |
| **5.1** | Receive and check evidence | Submitted artifact, learner explanation | Validated evidence package, missing-item report |
| **5.2** | Compare with the rubric | Validated evidence, tutor observations, skill criteria | Criterion-by-criterion findings |
| **5.3** | Classify the attempt | Criterion findings | Demonstrated/needs-practice judgement; review exception |
| **5.4** | Diagnose the missing skill | Unmet criteria and work errors | Specific gap and suggested recovery topic |
| **5.5** | Prepare constructive feedback | Findings, successful elements, missing-skill explanation | Learner feedback and recovery recommendation |
| **5.6** | Record a reviewable decision | Classified result, findings and rationale | Mastery/retry record to D3; assessment decision to D4 |
| **5.7** | Release approved project evidence | Recorded successful assessment and eligible artifact | Approved portfolio evidence to 7.0 |

**Why not add a diamond labeled “Pass?”** Diamonds and yes/no branch logic are typical **flowchart** devices. A DFD's 5.3 is still a *process* that emits different types of information (assessment results). The precise program branching belongs to a separate flowchart.

## 5. The Level 2 DFD: decomposition of 5.0

~~~mermaid
flowchart TB
    P4(("4.0 Capture evidence"))
    Tutor["Tutor / Assessor"]
    Learner["Learner"]
    D4[("D4: Rubrics and decisions")]
    D3[("D3: Progress")]
    P7(("7.0 Compile portfolio"))

    P51(("5.1 Validate evidence"))
    P52(("5.2 Compare against rubric"))
    P53(("5.3 Classify assessment"))
    P54(("5.4 Diagnose missing skill"))
    P55(("5.5 Prepare feedback"))
    P56(("5.6 Record decision"))
    P57(("5.7 Release approved evidence"))

    P4 -->|"Artifact and observed skill evidence"| P51
    P51 -->|"Validated evidence and completeness notes"| P52
    D4 -->|"Skill-specific criteria"| P52
    Tutor -->|"Observations and coaching evidence"| P52
    P52 -->|"Criterion findings and rationale"| P53
    P53 -->|"Unmet criteria and errors"| P54
    P53 -->|"Assessment outcome and strengths"| P55
    P54 -->|"Skill gap and recovery topic"| P55
    P55 -->|"Feedback and recovery recommendation"| Learner
    P53 -->|"Judgement and findings"| P56
    P54 -->|"Missing-skill rationale"| P56
    P56 -->|"Mastery or retry record"| D3
    P56 -->|"Assessment rationale and decision"| D4
    P53 -->|"Case requiring human review"| Tutor
    P56 -->|"Recorded qualifying result"| P57
    P51 -->|"Eligible artifact reference"| P57
    P57 -->|"Approved project evidence"| P7
~~~

### Read this without the picture

- Process 4.0 sends an exercise artifact to **5.1**, which validates completeness.
- **5.2** reads the supplied rubric from D4 and tutor observations and compares the artifact against them.
- **5.3** produces assessment findings. Work that needs improvement is described to **5.4**; the attempt's outcome goes to **5.5** and **5.6**.
- **5.4** identifies *what exact skill is missing*. **5.5** translates the findings into feedback for the learner.
- **5.6** stores a mastery/retry record in D3 and an assessment decision with rationale in D4.
- **5.7** receives a recorded, qualifying outcome and an eligible artifact reference, and forwards **only approved project evidence** to process 7.0.
- **5.3** can request tutor review where the evidence is ambiguous or requires human judgement.

**Important modelling assumption:** Not every attempt is passed to 5.7. The “recorded qualifying result” flow represents only an assessment that satisfies release criteria. The implementation would enforce that condition; the DFD describes the information needed. Privacy consent and publication approval must additionally be checked by the portfolio process before any public sharing.

## 6. Verify exact parent–child balancing

Now compare the inputs and outputs from Section 3 with the new diagram.

| Parent flow | Level 2 replacement | Balanced? |
| --- | --- | --- |
| P4 → 5.0, evidence | P4 → 5.1, evidence | Yes |
| D4 → 5.0, criteria | D4 → 5.2, criteria | Yes |
| Tutor → 5.0, observations | Tutor → 5.2, observations | Yes |
| 5.0 → Learner, feedback | 5.5 → Learner, feedback | Yes |
| 5.0 → D3, progress | 5.6 → D3, mastery/retry | Yes |
| 5.0 → D4, decision | 5.6 → D4, rationale/decision | Yes |
| 5.0 → P7, approved evidence | 5.7 → P7, approved evidence | Yes |
| 5.0 → Tutor, review request | 5.3 → Tutor, review case | Yes |

**Result:** Eight of eight parent boundary flows are represented. The child introduces only **internal** flows between processes 5.1–5.7, not new external entities or stores.

### Mistake worth catching

Suppose you add:

~~~mermaid
flowchart LR
    D2[("D2: Lessons")]
    P54(("5.4 Diagnose gap"))
    D2 -->|"Recovery lesson text"| P54
~~~

That arrow **crosses the boundary** of process 5.0 because D2 is outside it. But our parent 5.0 has **no D2 input**. The expansion would be unbalanced.

**Correct choices:**
- Keep 5.4's output as a **missing skill/recovery topic**, as our diagram does, and let other processes deliver the corresponding lesson; **or**
- Propose a deliberate change to Level 1 first (D2 → 5.0), then update and re-balance the context/affected diagrams.

Never fix this by silently hiding the arrow. This lesson explicitly chooses the first approach.

## 7. A different view: what happens when a learner struggles?

A DFD does not specify instruction order, but a small **companion flowchart** can help beginners understand how repeated attempts work. The following is **not** the Level 2 DFD itself.

~~~mermaid
flowchart TD
    A["New submission arrives"] --> B["Check work against rubric"]
    B --> C{"Is sufficient evidence of mastery available?"}
    C -->|"Yes"| D["Record demonstrated skill"]
    D --> E["Consider reviewed portfolio evidence"]
    C -->|"No"| F["Identify missing subskill"]
    F --> G["Give constructive feedback and practice option"]
    G --> H["Learner practises with different example"]
    H --> A
    C -->|"Unclear"| I["Request human review"]
    I --> B
~~~

**Text alternative:** Each attempt is assessed. Adequate evidence is recorded; insufficient evidence produces a targeted practice recommendation; ambiguous evidence is referred to a tutor. After additional practice, the learner submits a new attempt through the normal submission channel.

**Why does the loop not go directly from the learner to 5.1 on the DFD?** A new attempt travels **Learner → 4.0 Capture evidence → 5.1**, preserving the Level 1 design. The flowchart abbreviates this by saying “New submission arrives.”

## 8. Worked example: a spreadsheet learner

A fictional learner submits a five-item budget.

**Simple sample data (naira):**

| Item | Quantity | Unit price | Expected line total |
| --- | ---: | ---: | ---: |
| Pen | 3 | 100 | 300 |
| Book | 2 | 450 | 900 |
| Pencil | 4 | 50 | 200 |
| Folder | 1 | 300 | 300 |
| Eraser | 2 | 150 | 300 |
| **Grand total** | | | **2,000** |

The learner's document contains **₦2,100** as the total. It also contains five correct line totals.

### Trace the information

1. **5.1:** Receives the spreadsheet, explanation and any collected lab evidence. Checks that a file exists and is readable.
2. **5.2:** Reads rubric criteria: *accurate line calculations, correct grand total, reproducible formula*. Tutor observation confirms the learner tried independently.
3. **5.3:** Produces *needs practice*: the reported total differs from the expected ₦2,000.
4. **5.4:** Records the gap: addition across rows or a SUM range selection needs review. Do not assume which until the formula is inspected.
5. **5.5:** Sends precise feedback: “Your five line totals are correct. Recheck the cells included in the grand total; the expected result for these sample inputs is ₦2,000.”
6. **5.6:** Saves **needs-practice** against this attempt with evidence and a suitable explanation. It does not award the module.
7. **5.7:** Does **not** release the unapproved attempt as completed portfolio evidence.

After a new practice example, the learner submits again through process 4.0. If the new attempt passes, a revised decision can be recorded and approved evidence may proceed.

### Data dictionary: actual information objects

| Name | Example contents | Source → receiver | Essential check |
| --- | --- | --- | --- |
| Artifact evidence | \`task_id=budget-01\`, \`artifact_ref=sample-budget.xlsx\` | 4.0 → 5.1 | File readable and task matched |
| Rubric criteria | \`total_correct=true/false\`, \`formula_used=true/false\` | D4 → 5.2 | Versioned, criterion definitions clear |
| Tutor observation | \`notes=learner completed independently\` | Tutor → 5.2 | Authorized reviewer, relevant note |
| Criterion findings | \`total=2100, expected=2000, mismatch=100\` | 5.2 → 5.3 | Reference to evidence |
| Recovery gap | \`skill=SUM-range selection\` | 5.4 → 5.5 | Does not infer cause without checking |
| Assessment outcome | \`status=needs-practice\`, \`attempt=1\` | 5.6 → D3/D4 | Traceable, not overstated |
| Approved artifact | \`artifact_ref\` plus reviewed release status | 5.7 → 7.0 | Only after verified eligibility |

The exact fields are **illustrative designs**. No actual learning-progress database has been implemented in this repository.

## 9. Draw it yourself: paper first, software second

### Part A: paper or whiteboard

1. Draw a large rectangle to represent the **boundary of 5.0**. Everything inside is a child process.
2. Place seven small rounded shapes inside; write **5.1 to 5.7**, with the names from Section 4.
3. Outside the rectangle, draw **4.0, 7.0, Learner, Tutor, D3 and D4**.
4. Copy the eight boundary flows from Section 3 *exactly once each*.
5. Add the internal arrows from Section 5 and name the information passed.
6. Follow a passed assessment with a finger. Then follow a needs-practice attempt.
7. Check whether the **Tutor** can both provide observations and receive cases needing review.
8. Check whether a failed attempt incorrectly reaches 7.0.
9. Compare the boundary inventory with the finished image; repair any missing arrow.

### Part B: diagrams.net step-by-step

1. Open [diagrams.net](https://app.diagrams.net/). When asked about storage, use a **device/local** option if offered.
2. Start a blank diagram; give it a name such as \`DFD02-assessment-level2\`.
3. Drag rounded rectangles or circles for the seven **child processes**. You may use the diagram's available DFD stencil, but keep notation consistent.
4. Place external elements and the D3/D4 store shapes around the process group. Use the native datastore shapes when available.
5. Label each element **before** connecting. This reduces mislabeled arrow confusion.
6. Connect one external input at a time, then internal flows, then outgoing boundary flows.
7. Label each arrow with the **data being carried**. Avoid labels such as “approve now” or “press submit.”
8. Reposition overlapping labels until a classmate can read them.
9. Save the **editable** file. Export a readable PNG or PDF, if available.
10. Reopen the editable file, compare it with the boundary table, and correct any lost connector.

Menus change with software releases; the goal is to complete these drawing tasks, not memorize the location of a particular button. No account is required to understand or draw the DFD.

### Part C: Mermaid and Markdown

In a Markdown lesson, a Mermaid diagram begins with a fenced \`mermaid\` block. Copy the complete code from Section 5, change a label and view it in a compatible Markdown renderer. GitHub generally supports Mermaid rendering in Markdown files.

**Try a deliberate error:** Change \`P56 -->|"Mastery or retry record"| D3\` to \`D3 -->|"Mastery or retry record"| P56\`. Explain why the direction is wrong. Restore the original before submitting.

## 10. Five common decomposition mistakes

| Mistake | Why wrong | Repair |
| --- | --- | --- |
| Add D2 recovery materials to the child with no D2 parent flow | New outside-to-inside input violates balancing | Add parent flow first or keep recovery recommendation internal |
| Draw diamond “Passed?” as the DFD's 5.3 | Confuses control flow with data transformation | Use a process with labelled result flows; reserve diamond for flowchart |
| Connect Learner directly to 5.1 | Bypasses submission process 4.0 in the Level 1 contract | Send through 4.0 → 5.1 |
| Send every attempt directly to the portfolio | A retry or failed attempt isn't completed mastery | Have 5.7 forward qualifying, reviewed evidence only |
| Record only successful attempts | Tutor cannot identify recurring subskills or improvement | Store appropriate retry evidence and rationale as permitted |

## 11. Guided exercise: restore a missing boundary flow

A student's child DFD has P4 → 5.1, D4 → 5.2, Tutor → 5.2, 5.5 → Learner, 5.6 → D3 and 5.6 → D4, but it does **not** show 5.7 → P7 or 5.3 → Tutor.

**Task:** List the two missing parent flows and say which Level 2 subprocess should produce each.

**Answer:** **Approved project evidence** from **5.7 → 7.0**, and **cases needing human review** from **5.3 → Tutor**. There should be eight parent boundary flows; this faulty diagram shows only six.

## 12. Independent assignment: Level 2 for a digital café

The digital café's Level 1 process **3.0 Check and Fulfil Print Request** exchanges these flows:

- Customer/order intake process → 3.0: print order with requested copies and file reference.
- Price table → 3.0: current printing rates.
- Staff reviewer → 3.0: print-quality assessment.
- 3.0 → customer-facing process: job status and estimated price.
- 3.0 → print-job records: reviewed job outcome.
- 3.0 → staff reviewer: jobs needing manual review.

**Your assignment:** Draw process 3.0 as a Level 2 DFD.

Requirements:
1. Invent **at least five well-named processes**, numbered 3.1–3.5 or more.
2. Preserve all six parent boundary flows without directly connecting a customer entity to the price table.
3. Show how a missing/unreadable document becomes **manual-review information**, not an invented successful print.
4. Give a short data dictionary for five arrows.
5. Add a diagram text description so someone who cannot see it understands the information movement.
6. Identify two differences between your DFD and a procedural flowchart.
7. Save and submit \`DFD02-digital-cafe.md\` (or a paper drawing with explanation).

**Safety:** Use fictional customer names and invented documents. Do not upload real private print jobs for training.

### One possible model answer (review only after attempting)

~~~mermaid
flowchart TB
    Intake(("2.0 Order intake"))
    Price[("Rates table")]
    Staff["Staff reviewer"]
    Output(("4.0 Customer-facing response"))
    Jobs[("Print-job records")]

    P31(("3.1 Validate print file and request"))
    P32(("3.2 Calculate proposed price"))
    P33(("3.3 Review feasibility and quality"))
    P34(("3.4 Prepare job outcome"))
    P35(("3.5 Record reviewed outcome"))

    Intake -->|"Print order, copy count and file reference"| P31
    P31 -->|"Validated or problematic job details"| P32
    Price -->|"Current printing rates"| P32
    P32 -->|"Priced job details"| P33
    Staff -->|"Print-quality assessment"| P33
    P33 -->|"Feasibility findings"| P34
    P33 -->|"Request for manual review"| Staff
    P34 -->|"Status and estimated price"| Output
    P34 -->|"Reviewed result to store"| P35
    P35 -->|"Reviewed job outcome"| Jobs
~~~

**Text alternative:** The incoming print order passes through file validation, pricing and quality review. Proposed price comes from the rate store. Staff observations contribute to a feasibility review, which can request manual intervention. A reviewed status goes to the customer-facing process and the job record is saved.

**Instructor caveat:** This solution is one logical abstraction; a real café may have additional payment, queue, safety and consent processes. Their extra boundary flows require a revised **parent** before inclusion.

## 13. Assessment: 20-point rubric

| Category | Points | Evidence |
| --- | ---: | --- |
| Parent boundary correctly inventoried | 4 | Complete input/output list before drawing |
| Subprocesses and meaningful transformation | 4 | Numbering and names correct; no meaningless process |
| Flow directions, stores and labels | 4 | Named data and proper process-mediated paths |
| Balance and exception handling | 4 | Parent flows preserved; unreadable files not “magically” accepted |
| Clarity, data dictionary and explanation | 4 | Another beginner can follow the diagram |
| **Total** | **20** | **Suggested pass:** at least 16/20, with no major balancing or privacy error |

Learners may submit paper diagrams, screenshots or accessible text representations if they demonstrate the same reasoning. Reattempt with different data after feedback rather than memorizing one picture.

## 14. Quick questions and explanations

1. **Which Level 1 process did we decompose?** Process **5.0: Assess and support**.
2. **What numbers should children of 5.0 use?** 5.1, 5.2, 5.3, and so on.
3. **Can a child introduce a new D2 store input?** Not without first changing the parent interface and then rebalancing.
4. **Why is Tutor visible on the Level 2 diagram?** It supplies observations and receives human-review cases crossing process 5.0's boundary.
5. **Why use a separate process for recording decisions?** To show that reviewed information is stored in D3/D4 and stays available for later progress checks.
6. **What does the portfolio receive?** **Approved** evidence, not every attempt.
7. **Should a new learner attempt feed directly into 5.1?** No; it enters the whole system via capture process 4.0.
8. **Why use a flowchart as well?** A flowchart illustrates sequence/decisions; the DFD illustrates data transformation and storage.

## 15. Offline recap and next lesson

**Draw on paper:** Recreate Section 5 with seven circles, six outside elements and eight boundary arrows. Fold away the model and try it again. If you cannot reconstruct a flow, revisit the Section 3 inventory, not the entire tutorial.

**Remember:**
- **Parent first:** copy all external exchanges.
- **Children second:** break down transformations into numbered, smaller jobs.
- **Balance last:** compare every boundary crossing, both directions.
- **Data, not control:** meaningful named information travels along each arrow.

**Next:** [DFD03: Balancing, error detection and data dictionaries](DFD03.md).  
**Earlier:** [DFD01: Level 1 DFD](DFD01.md).  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md).  
**Software reference:** [diagrams.net](https://app.diagrams.net/), [Mermaid syntax](https://mermaid.js.org/syntax/flowchart.html).

---

**Authoring and verification note:** The diagrams are text-based and designed to render in Mermaid-compatible Markdown. The tutorial and calculations were reviewed for internal consistency during authorship; no classroom pilot, paid-software dependency or operational learning-management system is implied.

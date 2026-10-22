# DFD03: Balancing Data Flow Diagrams, Finding Errors and Writing a Data Dictionary

**Module:** DFD03  
**Track:** Systems analysis, software engineering and requirements analysis  
**Level:** Beginner-to-intermediate, with practical validation exercises  
**Prerequisites:** [DFD01: Level 1 DFD](DFD01.md) and [DFD02: Level 2 DFD](DFD02.md)  
**Estimated study time:** 2–3 hours, plus a 60–90 minute assignment  
**Required resources:** Paper/pencil, this Markdown file; optional [diagrams.net](https://app.diagrams.net/) and Mermaid-compatible Markdown viewer  
**Price / hardware:** Free, offline-capable with printed text and hand-drawn diagrams  
**Status:** Complete written tutorial; independent novice usability testing and external application click-through testing remain outstanding  
**Document date:** 2026-10-16

> A DFD with neat boxes can still be wrong. This lesson teaches you to **prove that a diagram represents the right information**, diagnose mistakes, and document each important data flow so another person could understand or implement the design.

## 1. A familiar problem: the missing receipt

Imagine a shop with this informal description:

> A customer brings an order, the shop checks prices, confirms payment, records a sale and gives the customer a receipt.

Someone draws a diagram that shows the order entering and the sale going into a book. They forget the receipt. Would the picture represent the whole requirement?

**No.** A real system promises a receipt, yet the drawing never shows that information going back to the customer.

This is a **balancing problem**: an output visible at the big-picture level vanishes from the more detailed design.

### Outcomes

By the end, you will be able to:

1. Define parent–child DFD balancing in ordinary language.
2. List the external inputs and outputs of a context, Level 1 or Level 2 process.
3. Match each parent flow to one or more equivalent child boundary flows.
4. Detect missing inputs, invented outputs, unsafe shortcuts, “black holes,” “miracles,” “gray holes” and other common diagram defects.
5. Distinguish **balancing**, **semantic correctness** and **visual neatness**.
6. Build a useful data dictionary for flows, records and fields.
7. Correct two deliberately faulty example diagrams.
8. Produce an independently validated DFD package using only Markdown and diagrams.

## 2. First recall: what a DFD is and is not

| Question | DFD answers? | Why |
| --- | --- | --- |
| What data does the customer submit? | **Yes** | External input flow |
| Which process reads prices? | **Yes** | Process–store data flow |
| What information is stored? | **Yes** | Logical data store |
| What exact code runs on the server? | **No** | Implementation detail |
| Is an “if payment approved” branch followed? | **Not as control logic** | Flowchart or state model handles this |
| What data leaves an assessed process? | **Yes** | Output flow |
| Which screen appears first? | **No** | UI flow / interaction design |

A DFD models information movement and transformation. It can be drawn **without any application being implemented**. None of the learning-system stores in the [curriculum graph](../tutorial%20graph.md) should be mistaken for a deployed database.

## 3. What balancing really means

Think of a box with three pipes entering and two leaving. You open the box and draw what happens inside. You cannot casually erase one pipe or invent an outside pipe that never existed.

A **parent process** is the process being expanded. Its **child diagram** is a drawing of the smaller processes inside it.

**Balancing rule:** The child diagram must preserve all **information crossing the parent boundary**. It may show additional *internal* flows and processes, but should not lose meaningful external exchanges or invent unrelated outside inputs or outputs.

### The simple parent

~~~mermaid
flowchart LR
    L["Learner"]
    P(("5.0 Assessment"))
    D4[("Rubric store")]
    D3[("Progress store")]
    L -->|"Practice evidence"| P
    D4 -->|"Rubric criteria"| P
    P -->|"Feedback"| L
    P -->|"Assessment record"| D3
~~~

**Text alternative:** A learner submits evidence to assessment process 5.0. Rubric criteria are read from a store. Feedback is sent back to the learner and an assessment record is saved.

### A balanced expansion

~~~mermaid
flowchart LR
    L["Learner"]
    D4[("Rubric store")]
    D3[("Progress store")]
    P51(("5.1 Check evidence"))
    P52(("5.2 Evaluate"))
    P53(("5.3 Explain result"))
    P54(("5.4 Record result"))
    L -->|"Practice evidence"| P51
    P51 -->|"Checked evidence"| P52
    D4 -->|"Rubric criteria"| P52
    P52 -->|"Findings"| P53
    P53 -->|"Feedback"| L
    P53 -->|"Assessment result"| P54
    P54 -->|"Assessment record"| D3
~~~

**Text alternative:** Evidence first enters check process 5.1, then evaluation 5.2, which also reads criteria. Process 5.3 sends feedback to the learner and its result to process 5.4, which writes the progress store.

This small demonstration has **four parent boundary flows** and **four corresponding child boundary flows**. The internal arrows (5.1 → 5.2 → 5.3 → 5.4) do not need parent counterparts.

**Caution:** This is a deliberately simplified practice example, *not* the full assessment contract from DFD01/DFD02. The real process 5.0 has eight boundary flows, including tutor and portfolio exchanges. Always compare a child with **its own declared parent**.

## 4. The five-step balancing method

1. **Freeze the parent contract.** Copy all arrows that cross the parent boundary.
2. **Make an inventory table.** For each arrow write sender, data name, recipient and direction relative to the parent.
3. **Draw the child processes.** Keep the original boundary visible; distinguish external neighbours from internal child processes.
4. **Match boundary exchanges.** Map each parent flow to a corresponding child flow (or coherent group of equivalent flows). Internal arrows do not change the contract.
5. **Inspect meaning, not just count.** Check that labels mean the same thing, directions are correct, no data is silently dropped, and outputs are supported by actual inputs.

### Recommended balance worksheet

| Parent flow | Direction | Child equivalent | Description still agrees? | Result |
| --- | --- | --- | --- | --- |
| Order details | In | Customer → 2.1 | Yes | Pass |
| Price data | In | D1 → 2.2 | Yes | Pass |
| Payment confirmation | In | Cashier → 2.3 | Yes | Pass |
| Sale record | Out | 2.4 → D2 | Yes | Pass |
| Receipt | Out | 2.5 → Customer | Yes | Pass |
| Review exception | Out | 2.3 → Cashier | Yes | Pass |

**Do not rely on counts alone.** If someone replaces “payment confirmation” with “customer password,” there are still six arrows but the meaning is wrong and the design is unsafe.

## 5. Complete case study A: shop sales

### 5.1 Define our boundary and parent contract

A store runs a simple sales-recording process **2.0**. Its external-neighbour elements are Customer, Cashier, D1: Product Catalog and D2: Sales Ledger.

| ID | Data flow across process 2.0 | From → to |
| --- | --- | --- |
| S1 | Requested items and quantities | Customer → 2.0 |
| S2 | Current product prices | D1 → 2.0 |
| S3 | Verified payment status | Cashier → 2.0 |
| S4 | Receipt details or clear transaction result | 2.0 → Customer |
| S5 | Verified sale entry | 2.0 → D2 |
| S6 | Exception for manual review | 2.0 → Cashier |

We intentionally leave stock reservation, refunds, tax, payment gateway integration and identity verification out of this **small learning model**. A production design would need the corresponding processes, inputs, outputs and policies.

~~~mermaid
flowchart LR
    C["Customer"]
    CA["Cashier"]
    D1[("D1 Product Catalog")]
    D2[("D2 Sales Ledger")]
    P(("2.0 Record sale"))
    C -->|"Requested items and quantities"| P
    D1 -->|"Current product prices"| P
    CA -->|"Verified payment status"| P
    P -->|"Receipt details or transaction result"| C
    P -->|"Verified sale entry"| D2
    P -->|"Exception for manual review"| CA
~~~

**Text alternative:** Customer sends items and counts; catalog sends price data; cashier sends verified payment status. Process 2.0 sends the customer's result, saves a verified sale in the ledger and can send exceptions to the cashier.

### 5.2 Build the balanced Level 2 drawing

~~~mermaid
flowchart TB
    C["Customer"]
    CA["Cashier"]
    D1[("D1 Product Catalog")]
    D2[("D2 Sales Ledger")]

    P21(("2.1 Validate order details"))
    P22(("2.2 Price requested items"))
    P23(("2.3 Reconcile payment status"))
    P24(("2.4 Prepare verified sale entry"))
    P25(("2.5 Prepare receipt or result"))

    C -->|"Requested items and quantities"| P21
    P21 -->|"Checked item list and quantities"| P22
    D1 -->|"Current product prices"| P22
    P22 -->|"Calculated amount and order data"| P23
    CA -->|"Verified payment status"| P23
    P23 -->|"Verified transaction details"| P24
    P23 -->|"Exception for manual review"| CA
    P24 -->|"Verified sale entry"| D2
    P24 -->|"Recorded sale data"| P25
    P23 -->|"Unsuccessful transaction status"| P25
    P25 -->|"Receipt details or transaction result"| C
~~~

**Text alternative:** The order is checked, priced, matched against cashier payment status and prepared for recording. Only verified transactions reach the ledger. An unsuccessful result can be explained to the customer, and a problem needing review reaches the cashier.

**Design assumption:** Process 2.3's “verified transaction details” output exists only for legitimate confirmed payments. The actual business rules require a separate specification and tests. A data-flow arrow alone does not enforce payment security.

### 5.3 Prove it is balanced

| Parent flow | Child counterpart | Assessment |
| --- | --- | --- |
| Customer's requested items | Customer → 2.1 | Present |
| Catalog prices | D1 → 2.2 | Present |
| Cashier's verified payment status | Cashier → 2.3 | Present |
| Customer's receipt or transaction result | 2.5 → Customer | Present |
| Verified sale entry to ledger | 2.4 → D2 | Present |
| Review exception to cashier | 2.3 → Cashier | Present |

**Six out of six parent flows have a meaningful child equivalent.** An internal extra arrow is fine because it does not cross the parent boundary.

### 5.4 What if the receipt is missing?

Remove 2.5 → Customer and the child no longer fulfills S4. It is unbalanced, even if every other shape looks beautiful.

**Fix:** Restore the transaction-result flow to the customer, and ensure its originating process has sufficient information from the recorded sale or unsuccessful transaction.

## 6. Complete case study B: find defects in a clinic appointment DFD

We now use an **invented appointment system and fictional patients only**. This is a systems-analysis exercise, not clinical guidance.

### 6.1 Parent requirements and flows

One appointment-booking process, **1.0 Book appointment**, exchanges:

| ID | Required parent exchange |
| --- | --- |
| C1 | Patient → 1.0: Appointment request with preferred date |
| C2 | Schedule store → 1.0: Available appointment slots |
| C3 | Receptionist → 1.0: Authorized booking correction |
| C4 | 1.0 → Patient: Confirmation or unavailable-slot response |
| C5 | 1.0 → Booking records: Approved booking entry |
| C6 | 1.0 → Receptionist: Exception requiring review |

### 6.2 Faulty Level 1 expansion

~~~mermaid
flowchart TB
    Patient["Patient"]
    Receptionist["Receptionist"]
    Schedule[("Schedule store")]
    Bookings[("Booking records")]

    A(("1.1 Receive appointment request"))
    B(("1.2 Find available slot"))
    C(("1.3 Confirm appointment"))

    Patient -->|"Appointment request"| A
    A -->|"Requested date and service"| B
    Schedule -->|"Available appointment slots"| B
    B -->|"Slot decision"| C
    C -->|"Confirmation or unavailable response"| Patient
    C -->|"Approved booking entry"| Bookings
~~~

**Text alternative:** The diagram accepts a patient request, checks a schedule and sends a confirmation and booking record. It contains no receptionist input or exception-to-receptionist output.

Find the defects *before reading the correction*.

**Answer:**
- Missing parent exchange **C3**, authorized correction from Receptionist.
- Missing parent exchange **C6**, review exception to Receptionist.
- Other existing paths may still need business validation. An arrow labelled “approved booking entry” is not by itself proof that conflict checking is correct.

### 6.3 Corrected expansion

~~~mermaid
flowchart TB
    Patient["Patient"]
    Receptionist["Receptionist"]
    Schedule[("Schedule store")]
    Bookings[("Booking records")]

    A(("1.1 Receive and validate request"))
    B(("1.2 Check schedule and conflicts"))
    C(("1.3 Prepare booking result"))

    Patient -->|"Appointment request"| A
    Receptionist -->|"Authorized booking correction"| A
    A -->|"Checked request and correction"| B
    Schedule -->|"Available appointment slots"| B
    B -->|"Slot decision and validated details"| C
    B -->|"Exception requiring review"| Receptionist
    C -->|"Confirmation or unavailable-slot response"| Patient
    C -->|"Approved booking entry"| Bookings
~~~

**Text alternative:** The receptionist may send an authorized correction through request validation; availability checking can return an exception to receptionist review. The patient still gets an appointment result and approved bookings are recorded.

**Important:** This is a logical teaching example. A real booking system needs explicit safeguards against double-booking, unauthorized edits and data leaks. Such constraints belong in requirements, architecture, data validation and tests, not magically in the appearance of a DFD.

### 6.4 Balancing sheet

| Exchange | Faulty version | Corrected version |
| --- | --- | --- |
| C1: Patient request | Present | Present |
| C2: Schedule availability | Present | Present |
| C3: Receptionist correction | **Missing** | Present |
| C4: Patient result | Present | Present |
| C5: Booking entry | Present | Present |
| C6: Receptionist exception | **Missing** | Present |

**Worked result:** Faulty diagram captures **4 of 6** parent exchanges; corrected diagram captures **6 of 6**.

## 7. Diagnose DFD errors systematically

### Seven high-value defect categories

| Error name | What it looks like | Why it matters | Correction |
| --- | --- | --- | --- |
| **Black hole** | Process receives input but produces no meaningful output | Information disappears | Identify a justified output or remove the unnecessary process |
| **Miracle** | Process creates a result without the necessary input | Unexplained information appears | Add a real source input at the right model level |
| **Gray hole** | Outputs require information not supported by available inputs | Partial plausibility hides an impossible calculation | Define missing input/logic, or reduce the claim |
| **Boundary imbalance** | Parent input/output missing or invented at child level | Child no longer implements the same contract | Compare every crossing with the parent |
| **Illegal shortcut** | Store ↔ store, entity ↔ store, or entity ↔ entity as an internal system flow | Transformation or system boundary becomes unclear | Introduce an appropriate process or move the interaction outside the model |
| **Direction/label error** | “Assessment result” shown flowing from learner to grader | Recipient/source swapped | Read each arrow as a sentence with subject/data/recipient |
| **Control-flow confusion** | “If yes,” “click button,” “loop until done” replaces data descriptions | DFD becomes a procedural flowchart | Use noun phrases for data and a separate flowchart for conditions |

**Additional warnings:** A process with only outgoing information may be a *miracle* if it lacks legitimate sources; a process with an output that could not be computed from its input may be a *gray hole* even when it has some inputs. Avoid rigidly classifying every read from static configuration as a miracle: first examine the declared sources and system boundary.

### Deliberately wrong shortcuts

~~~mermaid
flowchart LR
    C["Customer"]
    S1[("Sales ledger")]
    S2[("Profit summary")]
    C -->|"Order data: invalid direct-to-store path"| S1
    S1 -->|"Rows: invalid direct store-to-store path"| S2
~~~

**Text alternative:** The diagram wrongly connects the customer straight to the sales ledger and the ledger directly to a profit store. Neither arrow passes through a process.

**Fix conceptually:**
- Customer → **Record order** process → Sales ledger.
- Sales ledger → **Calculate or produce profit summary** process → Profit summary.

If a customer speaks directly to another customer outside the application, that communication usually falls **outside the DFD boundary**, rather than being modeled as an internal system flow.

## 8. Data dictionaries: no more vague arrows

A **data dictionary** describes the information mentioned in a DFD. It reduces the chance that two developers interpret “result,” “record” or “report” differently.

### Recommended entry template

| Field | Description | Example |
| --- | --- | --- |
| Flow ID and name | Stable human-readable identifier | S4: Transaction result |
| Meaning | Why the data exists | Tell customer what happened and any receiptable sale details |
| Origin | Source process or entity | 2.5 Prepare receipt or result |
| Destination | Where it goes | Customer |
| Structure | Component fields and types | transaction_id: text; status: enum; total: money |
| Required / optional | What must be present | status always required, receipt_id conditional |
| Validity rules | Allowed values and conditions | total is nonnegative and matches verified sale |
| Example | Fictional sample data | status=confirmed; amount_ngn=2000 |
| Security | Who may see/store it | Customer receives own transaction result only |
| Retention / source | Data provenance and storage expectation | Refer to documented financial-record policy |

**A dictionary is an analysis artifact, not automatically a SQL schema.** Field lengths, encryption, API syntax and storage indexes can be defined later when implementation requirements justify them.

### Worked flow entry: an appointment request

| Attribute | Definition |
| --- | --- |
| Identifier | C1 |
| Name | Appointment request |
| Description | Patient asks for an appointment for a specified service/date |
| Producer → consumer | Patient → 1.1 Receive and validate request |
| Fields | request_ref: text; preferred_date: date; service_code: text |
| Required fields | preferred_date and service_code |
| Constraints | Valid date format; requested service is offered |
| Fictional example | \`{request_ref:"SAMPLE-01", preferred_date:"2026-11-10", service_code:"GEN"}\` |
| Sensitivity | Appointment details may be personal; minimize collection and restrict access |
| Errors | Invalid date; unsupported service; conflicting or unavailable slot |

### Worked record entry: sale result

~~~json
{
  "transaction_id": "DEMO-003",
  "status": "confirmed",
  "currency": "NGN",
  "total_minor_units": 200000,
  "receipt_reference": "R-DEMO-003"
}
~~~

**Read carefully:** \`total_minor_units=200000\` denotes **200,000 kobo = ₦2,000**, if the system represents one naira as 100 minor units. That is a data-design convention we explicitly state, not an instruction to transfer money. The numbers are synthetic and no real payment occurs.

### Five data dictionary consistency checks

1. The name on the diagram must match or map clearly to the dictionary's flow ID.
2. A flow cannot claim fields its producing process has no source for.
3. Conditional data, such as \`receipt_reference\`, must explain when it exists.
4. Units and formats must be declared, especially money, dates, rates, area and location.
5. Privacy, source and allowed reader must be explicit for any sensitive information.

## 9. Use a balanced drawing *and* a requirements trace

A balancing table checks the external exchanges. A **requirements traceability table** asks whether important behaviors described in words have been represented at all.

| Requirement | DFD evidence | Additional analysis or test needed |
| --- | --- | --- |
| “A customer receives receipt details” | 2.5 → Customer | Correct price, receipt format, duplicate prevention |
| “Only paid sales are recorded” | Payment data to 2.3; verified entry from 2.4 | Transactional enforcement and payment reconciliation |
| “A learner who fails receives recovery guidance” | DFD02: 5.4 → 5.5 → Learner | Mastery criteria, alternative exercises, accessibility |
| “Invalid appointments are reviewed” | 1.2 → Receptionist | Specific escalation rules and authorized correction workflow |

Balancing alone cannot prove a system is safe, complete or implementable. It is one part of sound analysis.

## 10. A repeatable review workflow for any DFD

### On paper (no software necessary)

1. Draw a vertical line representing the **parent boundary**.
2. List parent inputs on the left and outputs on the right.
3. Number each flow; assign a short data noun.
4. Draw the expanded child processes inside a large outline.
5. For each input, trace where it first enters.
6. For each output, trace backward to credible source data.
7. Circle flows that have no exact or semantically equivalent parent match.
8. Check stores are connected through processes, not directly to people.
9. Write a data dictionary for critical arrows and state assumptions.
10. Ask another learner to explain the diagram without your help.

### In diagrams.net

1. Open the existing DFD source drawing (or create a blank canvas).
2. Duplicate the page or make a backup before changing shapes.
3. Place the parent flow inventory alongside the canvas for reference.
4. Mark every crossing at the parent boundary.
5. Use consistent process, external and datastore shapes.
6. Fix unlabeled or reversed connectors first.
7. Repair missing or unsupported external exchanges.
8. Add missing dictionary definitions in a Markdown document.
9. Save an editable source and export a legible file.
10. Compare the export with the Markdown explanation.

### In Mermaid Markdown

1. Open \`tutorials/DFD03.md\` in a Markdown viewer that supports Mermaid.
2. Locate the faulty appointment example in Section 6.2.
3. Copy the code block into a separate practice Markdown file.
4. Add an input from Receptionist to process 1.1 and an exception output from 1.2 to Receptionist.
5. Confirm all six boundary flows in the table.
6. Compare with Section 6.3's corrected diagram.
7. Add a text explanation so the lesson remains useful without image rendering.

**No paid drawing platform is a prerequisite.** The capability being assessed is understanding and checking data movement, not owning a particular drawing tool.

## 11. Guided defect-finding exercises

### Exercise A: a black hole

Process **3.1 Validate input** receives a completed registration form and has no output.

**Question:** What is missing?

**Answer:** Some meaningful output, such as validated registration data, a list of validation errors or an exception/report. The process cannot simply swallow the input.

### Exercise B: a miracle or gray hole?

Process **4.1 Calculate delivery cost** receives only a destination name but outputs an exact price determined by distance, weight and service category.

**Answer:** A **gray hole** if there is some input but insufficient data. Supply credible weight, distance/rate and service information or change the process/output claim. Calling it merely “priced order” does not fix the missing basis.

### Exercise C: mislabeled data

An arrow from **Student** to **Assess work** is labelled **“Mark completed.”**

**Answer:** That is a command-like description rather than the data the student provides. A better label is **“Submitted answers and supporting file.”** The grading result belongs on an outgoing arrow from assessment.

### Exercise D: false equivalence

Parent requires **Verified payment status** from Cashier. Child accepts **Payment amount stated by Customer** instead.

**Answer:** It is **not** balanced semantically, even if the child shows one incoming payment-related arrow. A customer's claim does not replace verification by the designated source.

### Exercise E: illegal shortcut

An external entity called **Learner** writes “Completion status” directly to a progress store.

**Answer:** Add an authorized **Evaluate and record completion** process between them, or revise the model to show how trustworthy mastery decisions are actually generated.

## 12. Independent assignment: audit the learning-service diagrams

Use our [DFD01 Level 1 model](DFD01.md) and [DFD02 Level 2 assessment model](DFD02.md).

**Required deliverables:**

1. Create a two-column inventory of **all eight boundary flows** into or out of DFD01's **5.0 Assess and support**.
2. Identify the child subprocess that represents each in DFD02.
3. Write a data dictionary for **at least eight named flows**.
4. Introduce **three deliberate errors** in a copy of the child diagram: one missing boundary flow, one wrong direction and one impossible output.
5. Write a short, convincing correction for each error.
6. Explain why directly feeding D2 lesson-library data into DFD02's 5.4 would require a **parent interface change** in the current model.
7. Compare DFD01's Context/Level 1 balance and DFD02's Level 1/Level 2 balance.
8. Submit a brief 200–350 word review describing the model's scope and limitations.

**Output:** One Markdown file (for example \`DFD03-independent-audit.md\`) containing the diagram text or a paper sketch reference, mapping tables, data dictionary, findings and corrections.

**Privacy rule:** Use fictional learners and test files. No real passwords, identity numbers, customer payment records or patient data.

### Answer key: the eight boundary crossings

| # | Parent flow | Child counterpart |
| --- | --- | --- |
| 1 | P4 → P5: Evidence | P4 → 5.1 |
| 2 | D4 → P5: Criteria | D4 → 5.2 |
| 3 | Tutor → P5: Observations | Tutor → 5.2 |
| 4 | P5 → Learner: Feedback | 5.5 → Learner |
| 5 | P5 → D3: Mastery/retry | 5.6 → D3 |
| 6 | P5 → D4: Assessment rationale | 5.6 → D4 |
| 7 | P5 → P7: Approved project evidence | 5.7 → P7 |
| 8 | P5 → Tutor: Human-review case | 5.3 → Tutor |

**Missing D2 recovery flow:** The parent 5.0 does not receive D2 content in DFD01. Directly adding D2 → 5.4 in the child creates a new outside input. Either revise the parent's declared inputs and its dependent models or keep 5.4 at the level of a *recommended recovery topic*.

**Possible errors to demonstrate:** delete 5.5 → Learner, reverse 5.6 → D3, and make 5.7 claim a portfolio pass without receiving a recorded qualifying result. Equivalent well-explained defects receive credit.

## 13. Grading rubric (25 points)

| Criterion | Points | What counts as demonstrated |
| --- | ---: | --- |
| Parent boundary inventory | 5 | Every meaningful external exchange accounted for |
| Semantic balance and mapping | 5 | Child sources/destinations and meanings correctly matched |
| Error detection and correction | 5 | Three distinct issues explained and repaired |
| Data dictionary quality | 5 | Fields, producers, consumers, rules and examples consistent |
| Clear, accessible explanation and ethical practice | 5 | Readable artifact, assumptions, confidentiality and limitations noted |
| **Total** | **25** | **Suggested mastery:** 20/25 with no serious unresolved boundary or privacy defect |

If the learner struggles, return to the relevant earlier lesson: [DFD01: elements and boundary](DFD01.md) or [DFD02: decomposition and parent flows](DFD02.md). A fresh independent scenario is preferable to repeating the same marked answer verbatim.

## 14. Fast revision quiz

**Q1. Does equal arrow count prove balancing?** No. Direction, meaning and source must correspond.

**Q2. What is the difference between an internal arrow and a boundary crossing?** An internal arrow connects child processes within the parent. A boundary crossing exchanges data with something outside that parent process.

**Q3. Can data stores appear in a DFD without naming PostgreSQL, MySQL or another product?** Yes. They model logical information storage.

**Q4. A process receives inputs and emits no outputs. What should be investigated?** A black hole, unless the modelling boundary or omitted outputs explain it.

**Q5. What does a gray hole mean?** The output needs more information than the listed inputs can support.

**Q6. Why have a data dictionary?** It makes flow names precise, checks field availability and reduces ambiguity between stakeholders.

**Q7. Can an external person write directly to a store in a standard system DFD?** Not as an internal system transaction; show a receiving/validating process.

**Q8. If an omitted flow reflects a genuine new requirement, should you simply hide it?** No. Update the parent contract and affected views, and document the change.

## 15. Checklist for future real-world systems

- [ ] Parent boundary and data flows explicitly defined.
- [ ] Every input and output has a corresponding child flow.
- [ ] Flow labels are specific data nouns, not user-interface commands.
- [ ] Every process has meaningful inputs and outputs.
- [ ] No gray-hole calculations or unjustified successful outcomes.
- [ ] All data stores have legitimate process-mediated exchanges.
- [ ] Sources and directions agree with actual responsibilities.
- [ ] Data dictionary has types, units, optionality and validity rules.
- [ ] Privacy and permissions are documented without leaking real records.
- [ ] No unsupported infrastructure or deployed database is claimed.
- [ ] Markdown diagrams are accompanied by accurate text explanations.
- [ ] A second reader can independently trace one success and one failure.

## 16. Further learning

- [DFD01 — Understanding and Drawing a Level 1 DFD](DFD01.md)
- [DFD02 — Level 2 Assessment and Recovery DFD](DFD02.md)
- [Tutorial Graph and curriculum DFDs](../tutorial%20graph.md)
- [diagrams.net drawing editor](https://app.diagrams.net/)
- [Mermaid flowchart syntax](https://mermaid.js.org/syntax/flowchart.html)

**Next:** [DFD04](DFD04.md) for diagrams.net, then [DFD05](DFD05.md) for Mermaid diagrams in Markdown. Both written tutorials exist; rendering and novice usability checks remain pending.

---

**Authoring note:** This is a complete written teaching resource, not a claim that it has been classroom-tested or that the example systems are deployed. Each example is deliberately simplified and its assumptions are explicitly stated.

# DFD04: Draw a Complete Data Flow Diagram in diagrams.net

**Module:** DFD04  
**Subject:** Practical systems analysis and diagramming software  
**Difficulty:** First-time diagrams.net user; beginner DFD concepts  
**Prerequisites:** [DFD01](DFD01.md), [DFD02](DFD02.md) and [DFD03](DFD03.md) recommended; Section 2 revises the essentials  
**Learning time:** About 2–3 hours including a full practical exercise  
**Main tool:** [diagrams.net / draw.io](https://app.diagrams.net/) in a supported browser  
**Alternatives:** draw.io desktop (if already installed), a blank sheet of paper or a supervised shared computer  
**Cost:** The core editor can be used without buying software; certain connected storage options need accounts and permissions  
**Required software skill:** Basic mouse/touchpad use, typing, saving and finding a file  
**Status:** Complete written tutorial; the instructions have been checked against vendor documentation, but an independent beginner classroom test has not yet been performed  
**Last reviewed:** 16 October 2026

> **Practical goal:** Start with an empty canvas and create, label, save, reopen, verify and export a balanced DFD for a fictional digital café. You will learn what each editor control does rather than merely copying a finished picture.

## 1. What will you make?

You will draw a Level 1 DFD for a small **digital café printing service**. A customer requests a document print job. The service checks the document and printing rates, prepares a quote, confirms payment with staff, approves the job, records the result and returns the job status.

**By the end you should be able to:**

1. Open a blank diagrams.net drawing without signing up for an unnecessary account.
2. Identify the canvas, shape palette, connector tools and format controls.
3. Draw consistent **external entities**, **numbered processes**, **data stores** and **labelled arrows**.
4. Add and modify text; move, resize and align elements.
5. Save an editable diagram in **.drawio** format, reopen it and export a readable PNG or PDF.
6. Check a diagram against an input/output inventory and explain it to a classmate.
7. Repeat the method on a new case without following the exact clicks.

**Finished example, before we touch the software:**

~~~mermaid
flowchart LR
    C["Customer"]
    S["Café staff"]
    D1[("D1: Printing rates")]
    D2[("D2: Print job register")]
    P1(("1.0 Validate request"))
    P2(("2.0 Prepare quote"))
    P3(("3.0 Approve job"))
    P4(("4.0 Record job outcome"))

    C -->|"Document reference and print request"| P1
    P1 -->|"Checked print specifications"| P2
    D1 -->|"Current print rates"| P2
    P2 -->|"Estimated price"| C
    P2 -->|"Priced job specifications"| P3
    S -->|"Verified payment status"| P3
    P3 -->|"Approved job details"| P4
    P3 -->|"Exception needing manual review"| S
    P4 -->|"Completed or reviewed job record"| D2
    P4 -->|"Receipt details and job status"| C
~~~

**Text description:** Customer sends a print request to validation. Validation sends checked print details to quotation. A rates store supplies prices. The quote goes back to the customer, and priced details go to job approval. Staff supplies verified payment information and receives exceptions. Approved job details go to recording. The record is saved to the job register; the customer receives receipt details and job status.

**Scope and honesty:** This is a logical teaching model, not a finished print-shop application. It deliberately simplifies printing mechanics, payment failure, privacy, audit logging and dispute resolution. Only a **verified and appropriately reviewed** job is eligible for a completion record. A production system requires more rules and additional external data flows.

## 2. Learn the four drawing elements first

A **data flow diagram (DFD)** is a picture of **information movement**, not the physical path of electricity, the order of clicking buttons or a database schema.

| Element | Meaning | Practical drawing choice |
| --- | --- | --- |
| External entity | Person or other system exchanging data with the modeled service | Rectangle; e.g., Customer |
| Process | An activity that checks, transforms or creates information | Rounded rectangle or circle, numbered 1.0, 2.0, etc. |
| Data store | Logical collection of data saved and later used | DFD open-ended store when available; a consistent labelled cylinder is an **approximation** |
| Data flow | A meaningful set of data sent from one element to another | Arrow **labelled with a noun phrase** |

**Example:** "Printing rates" is data, so it can label an arrow. "Click Print" is a user-interface action, so it is not a good DFD arrow label.

**Notation note:** Yourdon/DeMarco and Gane–Sarson DFD symbols are not identical. Use one teaching convention throughout the diagram and mention the convention in the title or notes. The finished Mermaid preview approximates stores as cylinders. In diagrams.net, you may use a proper **Data Flow Diagram** library/stencil if your version exposes one; otherwise use consistent simple shapes and label them clearly.

### Before drawing: count our elements

- **2 external entities:** Customer and Café staff.
- **4 processes:** 1.0 through 4.0.
- **2 data stores:** D1 and D2.
- **10 distinct data-flow arrows** in the worked model.

## 3. Prepare your workspace without confusing the learner

### Step 1: Open the editor

1. In a browser, type **https://app.diagrams.net/** in the address bar, then open it.
2. If asked where diagrams should be stored, choose **Device** for a local file. Cloud-storage options are not mandatory for this exercise.
3. If the editor opens a previous diagram, use **File > New** to create a new drawing.
4. Choose a **blank diagram** when prompted. Name it **DFD04-digital-cafe**.
5. Confirm creation so you can see the drawing canvas.

**Expected result:** You see a large mostly blank middle area. You should also see a shape palette (often left), menus and a formatting area (often right). The position and available categories may change as the software evolves.

**If “Device” is missing:** Select an available safe option that does not require uploading private data, or use paper. Do not grant a cloud provider broad file access just to complete a beginner exercise.

### Step 2: Recognize your controls

| Screen region | What it does | First practice |
| --- | --- | --- |
| Drawing canvas | Place objects and connectors | Click an empty spot to clear the selection |
| Shape palette / More Shapes | Select rectangles, circles, stores and symbols | Drag one rectangle to canvas |
| Menu bar | New, Save, Export, Arrange, View | Find the File menu |
| Format panel | Change style, text, alignment or geometry | Select your rectangle and change its fill/line if needed |
| Connector handles | Join shapes using directed lines | Hover/select a shape and inspect available arrows |
| Zoom controls | Adjust working size | Increase and decrease zoom without altering the design |

**Pause and check:** A diagram has not yet been drawn. First prove that you can select a shape, move it, click elsewhere and select it again.

## 4. Create the external entities

### Step 3: Add the Customer rectangle

1. Find a **rectangle** in the basic shape palette.
2. Drag it toward the **left** side of the canvas.
3. Double-click it (or use the editor's text-edit action) and type **Customer**.
4. Finish text editing and click an empty area.
5. Click the rectangle again, then drag it a little to confirm that the label stays attached.

**Expected:** One rectangle called Customer. It represents a person **outside** our modeled print workflow.

### Step 4: Add Café staff

1. Drag a second rectangle near the **upper/right** edge.
2. Label it **Café staff**.
3. Keep it a comfortable distance from the first: several arrows must connect to this entity.

**Why two entities?** The customer requests a service. Staff confirms a payment result and receives review exceptions. These are different responsibilities, so showing them as one box would obscure important information.

## 5. Create and number the processes

### Step 5: First process

1. Choose a rounded rectangle (or circle if following a circle-style DFD convention).
2. Put it inside the central system area.
3. Set its label to **1.0 Validate request**.
4. Make the shape large enough that the whole label fits without wrapping awkwardly.

### Step 6: Remaining processes

Repeat Step 5 three times with these names:

- **2.0 Prepare quote**
- **3.0 Approve job**
- **4.0 Record job outcome**

Arrange them roughly **left to right**, with space for arrows and labels. The diagram can be rearranged later.

**Why 1.0, not 1.1?** These are *Level 1* processes in this new example. Numbers 1.1 and 1.2 would describe further decomposition of **1.0** at Level 2.

**Mini-check:** Read only your process labels. Each should be a meaningful **action on data**: validate, prepare, approve, record.

## 6. Add data stores

### Step 7: Printing rates

1. Open **More Shapes** or the available library selector if you want a native DFD data-store symbol.
2. If that library is not available, use a basic **cylinder or an open-ended store shape** as your explicitly stated approximation.
3. Place it above or near **2.0 Prepare quote**.
4. Label it **D1: Printing rates**.

### Step 8: Print job register

1. Add a second matching store shape near **4.0 Record job outcome**.
2. Label it **D2: Print job register**.
3. Make both stores visually consistent: same symbol family, readable label and approximate size.

**Reminder:** These are **logical** stores. We are not installing MySQL, PostgreSQL or a payment gateway in this tutorial.

## 7. Draw directed connectors and label data

Most errors happen at this stage. For each arrow, ask: **who is sending what, and to whom?**

### Step 9: Learn one connector

1. Select or hover over **Customer** and inspect the connector handles/arrows around the shape.
2. Drag a connector from Customer to **1.0 Validate request** (or choose a connector tool and attach it at both ends).
3. Confirm the **arrowhead points toward 1.0**. If not, reverse its direction in the connector's formatting controls or reconnect it.
4. Double-click or select the connector's label area and type **Document reference and print request**.
5. Move the label away from shapes if it covers text.
6. Select either box and move it slightly. Verify that the connector remains attached.

**Expected:** Customer → 1.0. The flow is labelled with information, not “Submit button.”

### Step 10: Complete the full list

Use this table as the drawing contract. Add **one arrow at a time**; check its direction before continuing.

| # | Source | Destination | Exact label to write |
| --- | --- | --- | --- |
| 1 | Customer | 1.0 Validate request | Document reference and print request |
| 2 | 1.0 Validate request | 2.0 Prepare quote | Checked print specifications |
| 3 | D1 Printing rates | 2.0 Prepare quote | Current print rates |
| 4 | 2.0 Prepare quote | Customer | Estimated price |
| 5 | 2.0 Prepare quote | 3.0 Approve job | Priced job specifications |
| 6 | Café staff | 3.0 Approve job | Verified payment status |
| 7 | 3.0 Approve job | 4.0 Record job outcome | Approved job details |
| 8 | 3.0 Approve job | Café staff | Exception needing manual review |
| 9 | 4.0 Record job outcome | D2 Print job register | Completed or reviewed job record |
| 10 | 4.0 Record job outcome | Customer | Receipt details and job status |

**When two arrows go to the same box:** route the connectors on different sides where practical. Do **not** merge them into one unexplained line. An entity may send and receive different data.

**Critical beginner check:** Select arrow 6 and read aloud: “Café staff sends **verified payment status** to process 3.0.” The reverse direction changes the meaning.

### Step 11: Check for forbidden shortcuts

Do not connect:

- Customer directly to D2.
- D1 directly to D2.
- Customer directly to Café staff **as an internal system flow**.

Those relationships would bypass the processing responsibilities in our logical model. If two people speak directly outside the computer system, that conversation is normally **outside this DFD**, not an internal arrow.

## 8. Make the drawing readable without decorating it to death

1. Keep the two entities at the outer edge and the processes near the centre.
2. Put D1 next to the process that reads pricing; put D2 next to the process that records jobs.
3. Use the editor's **Arrange** and alignment/spacing tools where available to line up related process shapes.
4. Leave enough blank space for labels; shorten labels *only when meaning remains clear*.
5. Use adequate text size and contrast. Do not communicate process roles using colour alone.
6. Avoid overlapping arrows and long diagonal crossings; reposition shapes rather than hiding arrows.
7. Add a drawing title, such as **Digital Café Printing Service — Level 1 DFD (training model)**.
8. Add a small note: **Version 1; prepared for fictional practice; 16 October 2026**.

**Accessible caption to place in your Markdown submission:** “Two entities (Customer, Café staff) exchange print request, quote, payment verification and review information with four numbered processes. Two data stores supply rates and retain print-job outcomes.”

## 9. Save the editable source correctly

### Step 12: Save a .drawio file

1. Open **File > Save As** (or use the editor's save prompt).
2. Choose **Device** or another authorized location.
3. Name the source file **DFD04-digital-cafe.drawio**.
4. Keep the native **.drawio** format for editability.
5. Save it to a folder you can find.
6. Close the drawing and **reopen the file** using the editor's Open options.
7. Change a harmless label, save again and reopen once more if necessary.

**Expected:** The file opens with editable shapes, connectors and labels, rather than as one flattened picture.

The official draw.io guide recommends **.drawio** as a native editable file format. Saving only a screenshot is not the same as keeping an editable source. See [save formats](https://www.drawio.com/docs/manual/editor/save-file-formats/).

### Step 13: Export a readable PNG

1. Open **File > Export As > PNG**.
2. Choose a size or zoom that makes all arrow labels readable. Increase the zoom when necessary.
3. If you need the PNG to be reopenable for editing, select the option to **include a copy of the diagram**, if offered.
4. Export to an easy-to-find location.
5. Open the PNG outside the editor. Zoom in to confirm that all words and arrowheads remain readable.

Official guidance: [PNG export](https://www.drawio.com/docs/manual/export/export-to-png/).

### Step 14: Export or print a PDF

1. For a PDF export, choose **File > Export As > PDF** and review the available options.
2. Adjust cropping/page settings so the diagram is not cut off.
3. Export and open the result to check the text is legible.
4. **Privacy warning:** draw.io's web-based PDF export may send diagram data to its export server for PDF generation. If confidentiality matters, choose **File > Print** and your browser's **Save as PDF** destination (or an approved offline workflow) rather than server-side PDF export.

This distinction is documented by draw.io: [PDF export](https://www.drawio.com/docs/manual/export/export-to-pdf/) and [print to PDF](https://www.drawio.com/docs/manual/export/pdf-print-to/).

### Deliverables after saving

- Editable drawing: **DFD04-digital-cafe.drawio** on your own device or authorized storage.
- Viewable diagram: **DFD04-digital-cafe.png** or a PDF.
- Explanation: a short Markdown paragraph identifying actors, processes, stores and main flows.
- Verification: a checked balancing and quality table.

Our repository remains **Markdown-only for tutorial content**. Learner-generated drawing files are **exercise outputs**, not new tutorial source documents.

## 10. Worked validation: does the diagram express the correct system?

Use this model checklist to examine your own drawing:

| Validation question | Expected answer |
| --- | --- |
| Are Customer and Café staff outside the modeled print service? | Yes |
| Does every process have a unique number? | Yes: 1.0, 2.0, 3.0, 4.0 |
| Is pricing read through a process? | Yes: D1 → 2.0 |
| Can a customer put data straight into D2? | No |
| Is payment verification supplied by a distinct source? | Yes: Café staff → 3.0 |
| Are errors capable of reaching staff? | Yes: 3.0 → Café staff |
| Is the job outcome written to the store by a process? | Yes: 4.0 → D2 |
| Does the customer receive something useful back? | Estimated price and later receipt/status |
| Are **all ten** example arrows present and readable? | Yes |
| Is every piece of diagram text still readable in the exported image? | Yes |

**Limitations:** This checklist validates the **declared example**, not the completeness of a production print shop. A real project requires user interviews, error cases, privacy and financial controls.

## 11. Upgrade the exercise: balance against a context DFD

Our Level 1 diagram should correspond to a high-level context process for this example.

~~~mermaid
flowchart LR
    C["Customer"]
    S["Café staff"]
    P0(("P0: Digital café print service"))
    C -->|"Document reference and print request"| P0
    P0 -->|"Estimated price"| C
    P0 -->|"Receipt details and job status"| C
    S -->|"Verified payment status"| P0
    P0 -->|"Exception needing manual review"| S
~~~

**Text description:** At the system boundary, Customer sends a print request and receives a price estimate plus receipt/status. Café staff sends verified payment status and receives review exceptions. The pricing and job-register stores remain **internal** and do not appear in this context view.

| Context exchange | Level 1 counterpart |
| --- | --- |
| Customer → P0: request | Customer → 1.0 |
| P0 → Customer: estimate | 2.0 → Customer |
| P0 → Customer: receipt/status | 4.0 → Customer |
| Café staff → P0: payment verification | Café staff → 3.0 |
| P0 → Café staff: review exception | 3.0 → Café staff |

**Balance: five of five external boundary flows correspond.** The internal D1/D2 stores and internal process-to-process arrows belong only to the expanded view.

## 12. Practical software feature: make a diagram from Mermaid text

This is an **optional shortcut after** you can draw shapes yourself. It is not a replacement for understanding data movement.

In the current draw.io editor you can use **Arrange > Insert > Mermaid** (or the **+ > Mermaid** toolbar entry, where shown), paste Mermaid source and choose how to insert it.

- **Diagram option:** recent draw.io versions create an editable container of native diagram shapes. The Mermaid source can be kept with the group so you can re-edit and regenerate it. Group-level source editing may replace some manual geometry changes.
- **Image option:** inserts an SVG image. You can re-edit its Mermaid source, but you cannot individually manipulate shapes as separate drawing objects in that SVG image.

**Do not teach the outdated general claim that all converted Mermaid diagrams permanently lose their source.** The current editor introduced editable Mermaid-container support in July 2026. Behavior depends on choosing the correct insert option and using a compatible editor version. See [official insert/edit guide](https://www.drawio.com/docs/manual/mermaid/) and [July 2026 update](https://www.drawio.com/blog/mermaid-updates/).

### Tiny try-it

1. Save a backup of your hand-drawn example.
2. Choose **Arrange > Insert > Mermaid**.
3. Paste this:

~~~mermaid
flowchart LR
    Customer["Customer"] -->|"Order details"| P1(("1.0 Validate order"))
    P1 -->|"Validated request"| P2(("2.0 Prepare quote"))
~~~

4. Choose **Diagram** if you want individual editable shapes.
5. Insert it onto the canvas.
6. If available, select the Mermaid container and use its edit control to reopen the source.
7. Compare the automatically arranged diagram with your hand-drawn one. State what is preserved and what can change after regeneration.

**Alternate approach:** If the controls differ or the feature is missing, skip this optional step and proceed with the drawing already completed.

## 13. Troubleshooting table: common beginner problems

| What went wrong? | Likely cause | What to try safely |
| --- | --- | --- |
| “I can't see shapes.” | Palette hidden or wrong selection | Show shape palette / More Shapes; try basic rectangle |
| “The box moves but the arrow stays behind.” | Connector not attached to the shape | Reconnect using shape connection handles |
| “My arrow goes the wrong direction.” | Connector started at the recipient | Reverse or redraw, then read the arrow aloud |
| “Labels are hidden by lines.” | Crowded layout | Move boxes, bend connectors and reposition labels |
| “The text is tiny in the exported image.” | Export scale too low or canvas too wide | Increase export zoom; reduce unnecessary whitespace |
| “I lost my drawing.” | Never saved, browser storage cleared or unexpected location | Search for the .drawio file; use Save As and verify reopen next time |
| “The diagram opens as one picture.” | You saved only a flattened export | Reopen original .drawio or a supported export with embedded diagram data |
| “I was asked to sign into a cloud service.” | Chosen storage provider requires authorization | Use Device where possible; do not share unrelated files |
| “My PDF export isn't suitable for private data.” | Cloud PDF conversion may be used | Use local print-to-PDF with an approved browser or desktop workflow |
| “My diagram looks attractive but fails assessment.” | Missing/reversed flows or unnamed stores | Compare with the ten-arrow drawing contract and context table |

## 14. Independent assignment: a library borrowing system

**Do not reproduce the café example unchanged.** Draw a Level 1 DFD for a fictional school library.

**Requirements supplied by the client:**

- A student sends a borrowing request with a book identifier.
- The library-catalog store supplies book availability information.
- A librarian sends borrowing approval or rejection information.
- A process records an approved loan in a loan-records store.
- The student receives a borrowing result.
- Unavailable or conflicting requests can be sent to the librarian for manual review.

**Your job:**

1. Draw a **context DFD** with Student, Librarian and a single Library Service process.
2. Draw a **Level 1 DFD** with at least **three numbered processes**, **two logical stores**, both entities and well-labelled flows.
3. Keep the student outside both stores; include an approval validation before a loan is recorded.
4. Write **five data dictionary rows**: data name, sender, receiver, important fields, validation.
5. Compare the context boundary to the Level 1 exchanges.
6. Export a PNG/PDF, and verify that your editable .drawio source can be reopened.
7. Include a 100–200 word explanation plus a text description of your diagram.

### One possible answer structure

~~~mermaid
flowchart LR
    S["Student"]
    L["Librarian"]
    Catalog[("D1: Book catalog")]
    Loans[("D2: Loan records")]
    P1(("1.0 Validate request"))
    P2(("2.0 Check availability"))
    P3(("3.0 Record authorized loan"))
    S -->|"Book ID and borrowing request"| P1
    P1 -->|"Checked borrowing details"| P2
    Catalog -->|"Availability and book details"| P2
    P2 -->|"Availability finding"| P3
    L -->|"Borrowing approval or rejection"| P3
    P3 -->|"Approved loan details"| Loans
    P3 -->|"Borrowing result"| S
    P2 -->|"Conflict or unavailable-book case"| L
~~~

**Model limitations:** In a real library, approvals should be tied to a specific request and correctly verified, and inventory status should be updated safely. The model intentionally omits that extra detail. Do not falsely infer that drawing P3 alone prevents duplicate loans.

**Text alternative:** Student submits a book request for validation. Catalog availability is checked. Librarian provides approval/rejection. The recording process saves approved loans and responds to the student, while conflicts can be referred to the librarian.

## 15. Grading rubric (25 points)

| Criterion | Points | Demonstration |
| --- | ---: | --- |
| Correct use of the editor and consistent symbols | 5 | Correctly distinguishes people, activities and stores |
| Directed, labelled and meaningful flows | 5 | No important reversed or unlabelled arrows |
| Parent/context balancing | 5 | All external exchanges accounted for |
| Editable source and readable export | 5 | File saves, reopens and exports without losing legibility |
| Explanation, data dictionary and safe practice | 5 | Clear model and no misuse of real private data |
| **Total** | **25** | **Suggested mastery:** 20/25 with no critical privacy or boundary error |

**Remediation:** If lost in the editor, repeat Steps 3–9 with **only one entity, one process and one store**, then scale up. Do not require memorizing exact interface coordinates: software menus may change.

## 16. Knowledge check and answer key

1. **Why keep a .drawio file?** To preserve a source diagram you can reopen and edit.
2. **Why isn't a PNG alone always enough?** A normal PNG is flattened unless diagram data was embedded and retained.
3. **What is a data store?** Logical information saved and read by processes, not necessarily a particular database product.
4. **Why do we check arrow directions?** Reversing the arrow changes who sends and receives data.
5. **Can the customer directly write D2 in our DFD?** No; process 4.0 records the verified outcome.
6. **How many example Level 1 data flows should be present?** Ten.
7. **What is the context balance count?** Five external exchanges.
8. **Does the Mermaid insert tool automatically validate business logic?** No. It draws shapes from text; you must validate the actual DFD.
9. **Why not insist on a paid storage account?** Saving to Device allows core practice without unnecessary payment, account access or data exposure.
10. **Where does a failed print job go in a production system?** It needs an explicitly modelled exception and recovery route. Our simple training model sends review exceptions to staff but does not specify every failure.

## 17. Printable practice sheet

**No laptop available?** On paper, draw two entity rectangles, four process circles and two data stores. Copy the ten flows from Section 7. Now hide the answer and redraw from the written café story.

**Self-check:**

- [ ] I can open a blank drawing and label a shape.
- [ ] I can make and orient a connector.
- [ ] I can distinguish the four DFD elements.
- [ ] I have ten named flows and can explain each.
- [ ] My context diagram balances with the Level 1 drawing.
- [ ] I can save, reopen and export my work.
- [ ] I have completed a second scenario on my own.

## 18. Further learning and source documentation

- [DFD01 — Level 1 concepts](DFD01.md)
- [DFD02 — Level 2 decomposition](DFD02.md)
- [DFD03 — Balancing and dictionaries](DFD03.md)
- [DFD05 — Mermaid Markdown authoring](DFD05.md)
- [draw.io: Getting started with diagram storage](https://www.drawio.com/docs/getting-started/save-diagram-files/)
- [draw.io: Saving native .drawio formats](https://www.drawio.com/docs/manual/editor/save-file-formats/)
- [draw.io: Export PNG](https://www.drawio.com/docs/manual/export/export-to-png/)
- [draw.io: Export/print PDF and privacy note](https://www.drawio.com/docs/manual/export/export-to-pdf/)
- [draw.io: Mermaid source and editor options](https://www.drawio.com/docs/manual/mermaid/)

**What we have actually done:** Authored a complete written tutorial with diagram source examples and exercises. We have not installed the app on a learner's device, produced their drawings or completed a classroom usability test.

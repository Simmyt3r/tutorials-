# DFD05: Write, Render, Debug and Maintain Data Flow Diagrams in Mermaid Markdown

**Module:** DFD05  
**Subject:** Practical Markdown documentation and diagram-as-code  
**Difficulty:** First-time Markdown and Mermaid user; DFD concepts taught in earlier lessons  
**Prerequisites:** [DFD01](DFD01.md), [DFD02](DFD02.md) and [DFD03](DFD03.md) recommended; [DFD04](DFD04.md) is a helpful alternative drawing workflow  
**Learning time:** 2–3 hours including independent authoring and revision  
**Requirements:** A text editor (Notepad, VS Code, or a web editor) and a Mermaid-capable preview; paper/text-only route also works for conceptual practice  
**Recommended preview:** GitHub's Markdown file view or [Mermaid Live Editor](https://mermaid.live/)  
**Cost:** Free for the taught workflow; a paid service, AI tool, API key or npm install is **not required**  
**Output:** One Markdown file containing a complete, balanced DFD, text alternative, data dictionary and revision note  
**Status:** Complete written tutorial; a live beginner usability session and cross-renderer visual test are still outstanding  
**Documentation date:** 16 October 2026

> **What you will build:** A real, reusable Mermaid diagram *inside a Markdown tutorial*. You'll start with one rectangle and one arrow, then make a balanced Level 1 DFD, break it on purpose, diagnose the error, repair it, and finish with an independently written case study.

## 1. What is Mermaid, and why not draw everything by hand?

A diagram is made from boxes and arrows. You can draw those using a mouse in [diagrams.net](DFD04.md). Mermaid offers another method: **type a short description of the boxes and arrows, and a compatible viewer produces the picture.**

**An everyday analogy:** Instead of drawing a house, you write instructions such as “draw a room; place a door on the left; connect a path to it.” The rendering software uses these instructions to construct a drawing.

This makes diagrams easier to:

- revise as written requirements change;
- store beside your software and documentation in Git;
- compare before and after a change;
- copy into Markdown lessons without a separately managed image;
- inspect for missing labels and outdated processes.

**But Mermaid cannot tell whether the data flows are logically correct.** The human author must still validate the DFD, just as with a drawing made in diagrams.net.

### Learning outcomes

After finishing the tutorial you can:

1. Make and save a file ending in **.md**.
2. Create and render a **Mermaid fenced code block**.
3. Understand node IDs, visible labels, shape syntax, arrow direction, flow labels and layout direction.
4. Draw external entities, numbered processes and approximated data stores.
5. Explain the difference between valid Mermaid syntax and a valid DFD.
6. Repair at least three syntax/diagram errors.
7. Save and review a diagram change using GitHub or a local editor.
8. Provide text alternatives, data dictionary definitions and context balancing.
9. Deliver a second diagram from an unseen case, independently.

## 2. You need to know only three file concepts

| Term | Simple meaning | Example |
| --- | --- | --- |
| Text file | Stores typed characters | A shopping list |
| Markdown | A text format where simple characters mark headings, lists, links and code blocks | A document named **lesson.md** |
| Mermaid | A diagram description placed inside a Markdown code fence | A flowchart describing a learner assessment |

**The file extension matters:** **DFD05-practice.md** is a Markdown file. Its contents remain readable text in Notepad even if a viewer cannot render diagrams.

### Create your first Markdown file

**Option A: Windows Notepad**

1. Open Notepad.
2. Type the heading **# My First Diagram** on the first line.
3. Open **File > Save As**.
4. Enter the name **DFD05-practice.md**. Where Notepad allows a file-type choice, use **All files** rather than a text-only save filter to avoid accidentally naming it DFD05-practice.md.txt.
5. Choose **UTF-8** text encoding where offered.
6. Save somewhere easy to find, such as Documents.
7. Reopen the file with Notepad and verify the first line is present.

**Option B: VS Code or another existing text editor**

1. Open an empty file.
2. Type **# My First Diagram**.
3. Save as **DFD05-practice.md**.
4. Use the editor's Markdown preview **if it supports Mermaid**, or open the file on GitHub / use Mermaid Live Editor.

**Option C: On GitHub**

1. Open a repository where you have permission to make changes.
2. Choose **Add file > Create new file** where the interface offers it.
3. Give the file a name ending in **.md**.
4. Type your Markdown and commit it on a safe working branch or to a permitted location.
5. Open the rendered file to check the result.

GitHub supports Mermaid diagrams in Markdown. You do not need a local programming environment for this exercise. See [GitHub's official documentation](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).

**Alternative when internet is unavailable:** Write Markdown in a local text editor and keep the plain-text diagram description. Render it when a compatible preview becomes available; the conceptual assignment can be checked from the text.

## 3. Learn the code fence before learning the diagram

A **fence** is a line of repeated characters surrounding a code block. A Mermaid fence tells the Markdown viewer that the enclosed text is a diagram.

Type the following *literally* into your file (the three tildes are a valid Markdown fenced-code delimiter):

~~~~text
# My First Diagram

~~~mermaid
flowchart LR
    A["Learner"] -->|"Practice answers"| B(("Assess work"))
~~~
~~~~

**What should appear in a Mermaid-compatible preview:** One rectangle labelled Learner and a rounded assessment process, with an arrow labelled Practice answers pointing from the learner to the assessment.

Rendered version:

~~~mermaid
flowchart LR
    A["Learner"] -->|"Practice answers"| B(("Assess work"))
~~~

**Text alternative:** Learner provides practice answers to the Assess work process.

**Why tildes?** Markdown allows fenced blocks using either backticks or tildes. This repository uses triple-tilde examples consistently. If a tutorial you read elsewhere uses three backticks followed by mermaid, it serves the same purpose.

### First-time trouble

If the editor shows only the text, that is **not necessarily an error**. Notepad is a text editor; it does not automatically draw a diagram. Use GitHub's rendered Markdown view or a compatible preview. The raw source should always remain accessible.

## 4. Mermaid syntax, one piece at a time

### 4.1 The diagram declaration

~~~text
flowchart LR
~~~

- **flowchart** identifies the Mermaid diagram family.
- **LR** means *left to right*.
- **TD** or **TB** means *top to bottom*.
- Changing LR to TB changes layout preference. It does **not** change the meaning of any data flow.

### 4.2 Node ID versus label

~~~text
A["Student"]
~~~

- **A** is the node's stable source **ID**.
- **Student** is the text the learner sees.
- Keep IDs simple and unique within the diagram.
- You can change the visible label without breaking other references to A.

Avoid reusing an ID for two different people or stores.

### 4.3 Shapes that approximate DFD elements

~~~mermaid
flowchart LR
    E["External entity: Student"]
    P(("1.0 Process: Validate request"))
    D[("D1: Data store")]
    E -->|"Submitted details"| P
    P -->|"Validated record"| D
~~~

**Text alternative:** Student sends submitted details to process 1.0, which writes a validated record to data store D1.

Here are the conventional source forms used throughout our curriculum:

| Purpose | Mermaid example | Source meaning |
| --- | --- | --- |
| Entity rectangle | **E["Student"]** | Node E, visible label Student |
| Process circle/rounded node | **P(("1.0 Validate request"))** | Process P, visibly numbered |
| Store cylinder approximation | **D[("D1: Records")]** | Store D (not a promise of database technology) |
| Directed labelled arrow | **E -->\|"Request"\| P** | E sends Request to P |
| Text comment | **%% explanation** | Note ignored by Mermaid renderer |

**Notation limit:** Mermaid is a general diagram renderer and its shapes are **not a dedicated Yourdon or Gane–Sarson stencil**. If a formal standard requires open-ended DFD data stores or another specific shape, state your approximation or produce an approved native DFD drawing using diagrams.net. A cylinder does not magically turn a general flowchart into a rigorous DFD.

### 4.4 The direction of an arrow is the source of truth

These are *not* equivalent:

~~~mermaid
flowchart LR
    Student["Student"] -->|"Answers"| Assess(("Assess answers"))
    Assess -->|"Feedback"| Student
~~~

**Text alternative:** Student sends Answers into assessment; assessment sends Feedback back.

- **Student → Assess** means the student **provides** answers.
- **Assess → Student** means the service **returns** feedback.
- A reversed arrow can have perfectly valid Mermaid syntax and still be a logically **wrong DFD**.

### 4.5 Labels must say what data moves

Use **Requested items**, **Validated account details**, **Assessment record**, or **Printing rates**. Avoid labels like **Click Next**, **Start now**, **Wait 5 seconds**, because those are procedural or user-interface actions.

### 4.6 Add a comment without changing the diagram

~~~text
%% A simple request path using fictional data
flowchart LR
    C["Customer"] -->|"Request"| P(("1.0 Register request"))
~~~

The comment beginning with **%%** documents the source for future maintainers; it does not draw a new shape.

## 5. Complete practical project: a fictional digital café

We will write the **same logical model** used in [DFD04](DFD04.md), so you can compare code authoring with visual drawing.

### What the café does

Customer sends a document reference and print request. Request validation checks the specifications. Quotation reads current prices and returns an estimate. Staff supplies verified payment status. The system approves the job, passes exceptions to staff, records a reviewed outcome and returns receipt details.

### Step 1: List the actors, activities and data stores

| Symbol ID | Element type | Display label |
| --- | --- | --- |
| C | External entity | Customer |
| S | External entity | Café staff |
| P1 | Process | 1.0 Validate request |
| P2 | Process | 2.0 Prepare quote |
| P3 | Process | 3.0 Approve job |
| P4 | Process | 4.0 Record job outcome |
| D1 | Store | D1: Printing rates |
| D2 | Store | D2: Print job register |

**First checkpoint:** There are **eight nodes** (2 + 4 + 2).

### Step 2: Write the context view

Add a second Mermaid block to **DFD05-practice.md**:

~~~mermaid
flowchart LR
    C["Customer"]
    S["Café staff"]
    SYS(("P0: Digital café print service"))
    C -->|"Document reference and print request"| SYS
    SYS -->|"Estimated price"| C
    SYS -->|"Receipt details and job status"| C
    S -->|"Verified payment status"| SYS
    SYS -->|"Exception needing manual review"| S
~~~

**Text alternative:** At the whole-system boundary, Customer sends the print request and receives an estimate plus receipt/status. Staff sends payment verification and receives exceptions. The external interface contains five flows.

**Important:** The two internal stores should *not* appear in this context diagram. They appear in the detailed Level 1 view.

### Step 3: Enter the Level 1 source

Copy the following Mermaid code (without the enclosing fence markers) to a new Mermaid block in your Markdown file:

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

**Text alternative:** The two external entities are Customer and Café staff. Four processes validate, quote, approve and record a print request. The rates store is read by quotation, and the job register is written by record keeping. Customer receives an estimate and job status; staff provides verified payment information and receives exceptions.

**Second checkpoint:** Does the diagram contain exactly **ten named data-flow arrows**? Count the lines containing arrow notation. You should find ten.

### Step 4: Check context-to-Level 1 balancing

| Context flow | Level 1 equivalent |
| --- | --- |
| Customer → P0: request | Customer → P1 |
| P0 → Customer: estimate | P2 → Customer |
| P0 → Customer: receipt/status | P4 → Customer |
| Café staff → P0: verified payment | Café staff → P3 |
| P0 → Café staff: review exception | P3 → Café staff |

**Expected:** Five context exchanges, each represented in Level 1. The four process-to-process/store flows are internal to the expanded system.

### Step 5: Change one label safely

1. Find **P2(("2.0 Prepare quote"))**.
2. Change its visible text to **2.0 Calculate estimate**, keeping the node ID **P2**.
3. Check that the arrows **from P2** still connect correctly.
4. Explain the change: The process still produces estimated-price information; you changed only its display name.

**Lesson:** Stable node IDs make maintenance easier.

### Step 6: Read back from source

Ask a learner to read each arrow as a sentence:

- D1 sends **Current print rates** to P2.
- P3 sends **Exception needing manual review** to Café staff.
- P4 sends **Completed or reviewed job record** to D2.

If a sentence sounds wrong, the diagram is probably wrong even if it renders.

## 6. Store a diagram with your work in GitHub

Mermaid is powerful because the diagram **source is text**. This is useful for a Markdown-only curriculum.

**Basic GitHub workflow:**

1. Create or edit a Markdown file in a repository where you have write permission.
2. Add a heading, a Mermaid fenced block and a text description.
3. Preview the file when possible. If the editor preview lacks Mermaid support, use the committed file's rendered page or Mermaid Live Editor.
4. Commit a change with a descriptive message, for example **docs: add print service Level 1 DFD**.
5. Open the Markdown file in GitHub's normal rendered view to check that the graph appears.
6. Review the text diff between versions so you can see which node or flow changed.
7. If the picture no longer corresponds with the requirements, update both the Mermaid source and the data dictionary before merging.

**Git commands are optional:** A beginner can use GitHub's browser editing interface. A learner without a GitHub account can keep the **.md file locally** and still meet the diagram-authoring learning outcome.

### What source control helps with

| Change | Why reviewing the text matters |
| --- | --- |
| Rename P2 | See if only a label changed |
| Add a new external entity | Reconsider system boundary and balancing |
| Delete an arrow | Detect a possibly missing requirement |
| Change D1 to another store | Verify data ownership and data dictionary |
| Reorder lines | Usually no semantic change, but preview for layout differences |

**Do not paste secrets or private learner records into GitHub diagrams**, especially public repositories. Use imaginary sample names and data.

## 7. Debugging: errors that break Mermaid versus errors that break the DFD

### 7.1 Syntax problem: unknown node without intended definition

~~~text
flowchart LR
    Student["Student"] -->|"Answers"| Check(("Check answers"))
    Chek -->|"Feedback"| Student
~~~

**Why it is risky:** **Chek** and **Check** are different node IDs. Mermaid may treat Chek as a second node rather than the process you meant. The diagram may still render, but the feedback comes from the wrong box.

**Fix:** Use **Check** consistently for both flows.

### 7.2 Syntax problem: unclosed shape

~~~text
flowchart LR
    A["Learner" -->|"Work"| B(("Check"))
~~~

The node **A** lacks its closing bracket. This can cause a parser error.

**Fix:**

~~~text
flowchart LR
    A["Learner"] -->|"Work"| B(("Check"))
~~~

### 7.3 Renderer problem: the Markdown shows code instead of a diagram

Possible causes: the code fence is not labelled **mermaid**, the viewer does not support Mermaid, or you are viewing raw source.

**Fix:** Put the content in a Mermaid fence and view it in GitHub's rendered Markdown page or Mermaid Live Editor. Keep the source readable even without the preview.

### 7.4 Parse problem: special characters, reserved words, unsupported features

- Put visible labels in **double quotes** when punctuation or special characters are involved.
- Keep simple unique node IDs such as C, P1, P2 and D1.
- Avoid using reserved words such as the lowercase word **end** as an unquoted standalone node ID.
- Verify that your rendering tool supports any newer Mermaid features before using them.
- Start with **flowchart LR** and basic shapes when teaching beginners. Complex diagrams should be separated into smaller visual views.

### 7.5 Logic problem: a wrong arrow direction

~~~mermaid
flowchart LR
    L["Learner"]
    D[("D3: Progress store")]
    L -->|"Marks self as qualified"| D
~~~

**Text alternative:** This faulty diagram lets the Learner directly write a qualification to the progress store.

**Issue:** It is syntactically fine but logically wrong for the modeled learning service. A learner must submit work to an assessment process that verifies a result before an authorized process records progress.

**Corrected model:**

~~~mermaid
flowchart LR
    L["Learner"]
    A(("5.0 Assess evidence"))
    D[("D3: Progress store")]
    L -->|"Practice evidence"| A
    A -->|"Verified mastery or retry decision"| D
~~~

**Text alternative:** Learner provides evidence to an assessment process, which sends a verified decision to D3. This is a simplified standalone teaching fragment, not the full curriculum Level 1 contract.

### A practical debugger's checklist

| Symptom | First check | Repair |
| --- | --- | --- |
| Parser error | Brackets, quotation marks, Mermaid first line | Simplify to two nodes; add one line at a time |
| Extra unexpected box | Typo in node ID | Use the intended ID consistently |
| Wrong data direction | Source and recipient on each arrow | Reverse source/destination |
| Missing label | Arrow syntax has no data name | Add a meaningful flow noun |
| Raw code in viewer | Fence language and renderer capability | Use a supported preview |
| Diagram too wide | Many long labels in LR | Shorten labels carefully or use TB; don't drop flows |
| Store receives data directly from an actor | Missing processing step | Route data through a legitimate process |
| Parent and child no longer match | Boundary exchange changed | Rebalance all affected diagrams |
| Diagram looks different on another platform | Mermaid version/layout differences | Check supported syntax; keep a text alternative |

## 8. Write a data dictionary beside the diagram

Mermaid depicts the flow; a **data dictionary** explains the content of its labels.

| Flow | Origin | Destination | Meaning / example fields | Validation |
| --- | --- | --- | --- | --- |
| Document reference and print request | Customer | P1 | file_ref, copies, color_mode | File reference permitted; copies positive integer |
| Current print rates | D1 | P2 | paper_size, unit_price_ngn | Rate belongs to listed paper size |
| Estimated price | P2 | Customer | quote_ref, total_ngn | Calculated using quoted quantities/rates |
| Verified payment status | Café staff | P3 | quote_ref, verified_status | Must match quote and authorized confirmation |
| Exception needing manual review | P3 | Café staff | job_ref, reason_code | Reason is nonempty |
| Completed or reviewed job record | P4 | D2 | job_ref, reviewed_status, timestamp | Status backed by authorized outcome |

**Use fictional records.** The names above are a design proposal, not a claim that an operational database exists.

### Data correctness exercise

A café quotes **3 black-and-white pages at ₦40 each**. The estimated price is **₦120**. If a source file says ₦120 but the code's flow label implies a “paid amount,” explain why those are different.

**Answer:** A **price quote** is an estimate or proposed charge. A **verified payment status** is evidence of confirmed payment. The two may coincide numerically but cannot be treated as the same data.

## 9. Optional: bring Mermaid source into diagrams.net

The systems drawing workflow and the Markdown workflow complement each other.

1. Open [diagrams.net](https://app.diagrams.net/).
2. Use **Arrange > Insert > Mermaid** or the toolbar's **+ > Mermaid** option where present.
3. Copy the **source lines**, starting at **flowchart LR**, not the Markdown fence markers.
4. Choose **Diagram** to make an editable drawing group or **Image** to embed a single SVG representation.
5. Insert and inspect the diagram.
6. In compatible recent versions, the editable Mermaid container retains its source for re-editing; if you regenerate from source, manually adjusted geometry may be lost.
7. Export a readable image only if you need an additional visual file.

**Current-version nuance:** Draw.io's July 2026 improvements mean the statement “you can never re-edit source after importing Mermaid as shapes” is outdated for its current editable Mermaid container. See [official update](https://www.drawio.com/blog/mermaid-updates/) and [usage guide](https://www.drawio.com/docs/manual/mermaid/).

**Caution:** An exported drawing is not a substitute for the **.md source** required by this repository's tutorial policy.

## 10. Independent assignment: a community lending library

**Do not copy the café diagram and merely change the title.** Use this new scenario to show actual competence.

Requirements:

1. A **Student** requests a library book using a book ID.
2. The **Catalog store** provides book availability.
3. A **Librarian** provides approval or rejection for the borrowing request.
4. The system records approved loans in a **Loan Records store**.
5. The Student receives a borrowing result.
6. Conflicts or unavailable books are referred to the Librarian.

**Deliver one Markdown file named DFD05-library-practice.md** containing:

- A human-readable heading and short description.
- One **context DFD** with a single 0-level system process.
- One **Level 1 DFD** with at least three appropriately numbered processes, two stores and both external entities.
- A **text alternative** for each diagram.
- A balancing table mapping all external parent exchanges to child flows.
- A six-row data dictionary.
- A 200–300 word explanation of what the system does and **does not** guarantee.
- At least three reasons why a Mermaid diagram can render successfully but still be an incorrect DFD.

**Do not include actual student IDs, passwords or private lending histories.**

### Example context diagram (reference)

~~~mermaid
flowchart LR
    Student["Student"]
    Librarian["Librarian"]
    SYS(("P0: Library borrowing service"))
    Student -->|"Book ID and borrowing request"| SYS
    SYS -->|"Borrowing result"| Student
    Librarian -->|"Approval or rejection"| SYS
    SYS -->|"Conflict or unavailable-book case"| Librarian
~~~

**Text alternative:** Student submits a book request and receives a result. Librarian provides a decision and receives exception details. Four external exchanges are shown.

### Example Level 1 answer (view after your own attempt)

~~~mermaid
flowchart LR
    Student["Student"]
    Librarian["Librarian"]
    D1[("D1: Catalog")]
    D2[("D2: Loan records")]
    P1(("1.0 Validate request"))
    P2(("2.0 Check availability"))
    P3(("3.0 Authorize and record loan"))

    Student -->|"Book ID and borrowing request"| P1
    P1 -->|"Checked request"| P2
    D1 -->|"Availability data"| P2
    P2 -->|"Availability finding"| P3
    Librarian -->|"Approval or rejection"| P3
    P3 -->|"Approved loan record"| D2
    P3 -->|"Borrowing result"| Student
    P2 -->|"Conflict or unavailable-book case"| Librarian
~~~

**Text alternative:** Student's request passes through validation and availability checking. The catalog supplies availability. Librarian's approval or rejection contributes to loan authorization, which records approved loans and returns a borrowing result. Conflicts reach the librarian.

**Balance check:** The four context exchanges map to Student → P1, P3 → Student, Librarian → P3 and P2 → Librarian. Data-store flows and process-to-process flows are internal. A real borrowing system would also need atomic inventory updates and authorization enforcement; the DFD does not implement them.

## 11. Second challenge: diagram maintenance and peer review

A teammate edits the library Level 1 diagram and accidentally changes:

- the process ID **P3** into **P33** on one arrow;
- **Librarian → P3** into **P3 → Librarian** without changing the parent requirement;
- the visible store name from **Loan records** to **Patient records**.

**Questions:** Which is a source-ID typo, which is a semantic direction error, and which is an unreviewed domain/schema change?

**Answers:**

1. **P3 → P33** on one arrow is a reference inconsistency. Mermaid may silently create another node.
2. Reversing the approval input changes information flow, so the child no longer balances.
3. Renaming the store to an unrelated domain changes what the diagram means; it needs correction rather than cosmetic review.

**Professional practice:** Use a small, descriptive commit for each logical change and compare the before/after Mermaid text. Preserve the previous version so it can be restored.

## 12. Assessment rubric (25 points)

| Criterion | Marks | Evidence |
| --- | ---: | --- |
| Working Markdown and readable Mermaid diagrams | 5 | Valid fences and clear nodes, with a compatible render checked where available |
| Correct DFD elements and information labels | 5 | Meaningful entities, processes, stores and directed data |
| Context–Level 1 balancing | 5 | All external exchanges preserved |
| Data dictionary and version-safe maintenance | 5 | Clear field definitions, consistent IDs and traceable changes |
| Accessible explanation, independent work and ethics | 5 | Text alternatives, realistic limitations and safe synthetic data |
| **Total** | **25** | **Suggested pass:** at least 20, with no material data-flow or privacy defect |

**Alternative assessment:** If a learner cannot get a Mermaid-compatible preview because of limited internet or device access, evaluate correct Mermaid source and the accompanying text diagram/flow inventory. Record visual-render verification as *pending* rather than pretending it was tested.

## 13. Mini knowledge test with answers

1. **Why use .md?** It stores the explanation and diagram instructions as readable text.
2. **What starts a Mermaid flowchart definition?** A line such as **flowchart LR**.
3. **What is the difference between node ID and node label?** ID identifies the element in source; label is displayed to readers.
4. **What is wrong with an unlabeled DFD arrow?** The reader cannot tell what information is sent.
5. **Does changing LR to TB reverse data flow?** No. It affects layout preference only.
6. **Can a successful preview guarantee a correct DFD?** No; syntax correctness is separate from domain and balancing correctness.
7. **Why retain a data dictionary?** To define information meaning, origin, format, validation and permitted usage.
8. **Can this lesson be completed with paper?** The conceptual DFD and textual source can be authored offline; actual renderer verification requires a compatible renderer eventually.
9. **Why keep node IDs consistent?** Mistyped IDs can create unintended nodes and break intended flows.
10. **What should accompany complex visual diagrams?** Clear text alternatives and a boundary/flow description for accessibility.

## 14. Printable/offline practice sheet

Without a computer, write these three lines on paper:

~~~text
flowchart LR
    A["Student"] -->|"Question"| B(("1.0 Answer query"))
    B -->|"Answer"| A
~~~

Now answer: Which part is the external entity? Which is the process? What data flows in and out? How many arrows are there?

**Expected:** Student is the external entity; 1.0 Answer query is a process; Question enters and Answer leaves; there are **two arrows**.

Next draw the same information with boxes and arrows, then explain the diagram verbally or in writing.

### Learner completion checklist

- [ ] I can create, save and reopen a Markdown file.
- [ ] I can write and identify a Mermaid fenced block.
- [ ] I know node IDs, labels, shapes, arrows and direction.
- [ ] I made a context and balanced Level 1 DFD.
- [ ] I can explain why a renderer cannot validate system requirements.
- [ ] I fixed syntax mistakes and logical mistakes separately.
- [ ] I included text alternatives and a data dictionary.
- [ ] I completed the independent library case.
- [ ] I can explain changes made between two diagram revisions.

## 15. Where to go next

- [DFD01 — Level 1 DFD and the four elements](DFD01.md)
- [DFD02 — Level 2 decomposition](DFD02.md)
- [DFD03 — Balancing, defects and data dictionaries](DFD03.md)
- [DFD04 — Drawing in diagrams.net](DFD04.md)
- [Tutorial Graph](../tutorial%20graph.md)
- [Mermaid official flowchart reference](https://mermaid.js.org/syntax/flowchart.html)
- [Mermaid official syntax reference](https://mermaid.js.org/intro/syntax-reference.html)
- [GitHub: Creating diagrams in Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- [draw.io: Insert and re-edit Mermaid](https://www.drawio.com/docs/manual/mermaid/)

**Next curriculum work after DFD01–DFD05:** Continue the absolute-zero learning pathway beginning with Z01, while separately reviewing the diagramming lessons with true beginners and updating software-specific steps when interfaces change.

---

**Editorial note:** A completed written tutorial is not the same as a class-tested tutorial or a deployed software system. All accounts, files, books, customers, rates and processes in these examples are fictional. No real learner data is requested or needed.

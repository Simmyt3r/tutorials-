# Markdown Tutorial Authoring Template

**Use this for every new lesson.** Copy this file's structure into tutorials/<MODULE_ID>.md and replace all square-bracket prompts with real learning content. This template is **not itself a published learner tutorial**.

> **Quality policy:** Every actual lesson must explain concepts to a beginner, demonstrate the task, include labelled diagrams when useful, require practice, show correct expected results, troubleshoot common errors, and assess an independent variation. **No empty placeholder sections** in published files.

# [Module ID]: [Clear, beginner-friendly lesson title]

**Module ID:** [e.g., Z01, DFD02, WEB-T01, AIA-T01]  
**Track / level:** [Level and specialization or cross-cutting strand]  
**Audience:** [No experience assumed? What must they already know?]  
**Prerequisites:** [Replace with Markdown links to exact existing lesson IDs, using sibling targets such as Z01.md from within tutorials/, or write "None".]  
**Practical outcome:** [A learner can…]  
**Estimated learning time:** [Reading + doing + independent practice]  
**Required software/device:** [If none, state paper alternative]  
**Cost and access requirements:** [Free/paid, browser/desktop/mobile, data use and account needs]  
**Low-bandwidth/offline alternative:** [Practical alternative]  
**Lesson status:** planned | drafting | technical-review | beginner-review | published | needs-update  
**Author / reviewer:** [Names when known]  
**Last tested / tool version:** [Only verified facts. "Not yet tested" where applicable.]

## 1. Why does this matter?

[Start with a problem that a new learner recognizes, ideally from school, home, farm, shop, job or community. Describe the specific result learners will produce.]

**Before we start:** [Point to the finished example and tell learners what it does.]

## 2. What you will be able to do

By the end, you will be able to:

1. [Observable learner skill]
2. [Observable learner skill]
3. [Observable learner skill]

Do not use vague outcomes such as "Understand AI" without saying how a learner will demonstrate it.

## 3. A small story or everyday analogy

[Explain the core idea with an analogy, then state clearly where the analogy stops being accurate.]

### Simple diagram

~~~mermaid
flowchart LR
    A["Everyday starting point"] -->|"Information or action"| B["What changes"]
    B -->|"Result"| C["Practical outcome"]
~~~

**Text alternative:** [Explain every connection in the diagram in readable prose for users of assistive technology or Markdown renderers without Mermaid.]

**Try it:** [Tiny check before moving on.]

## 4. New terms, without jargon

| Term | Plain-English meaning | Practical example |
| --- | --- | --- |
| [Word] | [Clear meaning] | [Example] |

**Prerequisite recovery:** [Exact module IDs for forgotten building blocks.]

## 5. Tools and starting files

[Provide first-time install/open instructions and distinguish required versus optional tools.]

| Item | Why needed | Free, offline or accessible alternative |
| --- | --- | --- |
| [Tool] | [Task] | [Alternative] |

**Privacy / safety / licensing:** [Specific considerations for this topic. Use synthetic practice data by default. Explain any access, age, regional or account constraints and permissions.]

## 6. Watch and follow: first guided example

**Finished example:** [Show or describe the exact expected result.]

### Step 1: [One manageable action]

[Give the actual click, command or action. Do not assume the learner knows where it is.]

**What you should see:** [Concrete visual or output.]

**Why this works:** [One short concept.]

### Step 2: [Next action]

[Specific instructions.]

**What you should see:** [Concrete result.]

### Step 3: [Next action]

[Specific instructions.]

**What you should see:** [Concrete result.]

[Continue with as many tiny steps as necessary. Complex interfaces should be split into numbered micro-lessons instead of one giant unexplained instruction.]

### How the work flows

~~~mermaid
flowchart TD
    A["Input"] --> B["Transformation / work"]
    B --> C["Checked output"]
    C --> D["Save and share safely"]
~~~

**Text alternative:** Input is transformed, checked and then saved/shared safely. Replace with a precise account of the actual diagram.

## 7. Guided practice: we do it together

[Give a similar problem with different example values. Include at least two checkpoints and mistakes to avoid.]

## 8. Try it independently

**Your task:** [Specific realistic outcome, not merely "explore the software."]

**Provided sample data:** [Actual synthetic example or licensed attached sample link.]

**Rules:** [Time, allowed resources, whether hints are okay.]

**Deliver:** [Exact file type, diagram, explanation, test evidence or results.]

## 9. Expected result and answer key

[Show a working example or model solution. When useful, put the solution after the exercise so learners can attempt it first.]

**How to check:**
- [ ] [Explicit expected output]
- [ ] [Second expected output]
- [ ] [Can repeat with different data]

## 10. Common mistakes and how to recover

| Problem | Why it happens | How to fix it | Review lesson |
| --- | --- | --- | --- |
| [Error] | [Cause] | [Safe correction] | [Prerequisite ID] |

If access is blocked by device, account restrictions or cost, give an equivalent practice route instead of declaring the learner a failure.

## 11. Real-world mini-project

[Transfer the idea to a new school, shop, farm, health, research or community task. Use invented records or appropriately consented information.]

**Success:** [What a good result should do.]

## 12. Assessment rubric

| Criterion | Points | Demonstrated by |
| --- | ---: | --- |
| Concept explained accurately | 4 | [Observable evidence] |
| Tool or method used correctly | 4 | [Observable evidence] |
| Result verified independently | 4 | [Observable evidence] |
| Errors and limitations acknowledged | 4 | [Observable evidence] |
| Communication, accessibility and ethical handling | 4 | [Observable evidence] |
| **Total** | **20** | **Suggested mastery threshold: 16/20**, subject to essential safety criteria |

Use an accessible alternative for communication/performance when appropriate. Do not grade learners on personality, accent, eye contact, disability or a vendor subscription.

## 13. Quick knowledge check

**Questions:** [At least five, covering meaning, application, a common error, reasoning and transfer.]

**Answers and explanations:** [Give actual answers; explain *why*.]

## 14. Recap and related lessons

**You learned:** [Three specific takeaways.]

**Previously:** [Actual prerequisite Markdown lesson links, if published.]

**Next:** [Planned or published module ID; do not create broken links to nonexistent files.]

**Further reading:** [Verified, stable sources and official tool documentation where relevant.]

## 15. Printable/offline practice sheet

[Short exercise that does not depend on continuous internet access; include sample data.]

## 16. Author verification record

- [ ] Examples and calculations were verified.
- [ ] Links and Markdown code fences were checked.
- [ ] Diagrams render and have meaningful text alternatives.
- [ ] Version-specific software steps were tested on the stated platform.
- [ ] Independent assignment and answer key agree.
- [ ] Sample data is safe and appropriately licensed.
- [ ] A novice reader reviewed the instructions; confusion was repaired.
- [ ] Accommodations and low-bandwidth alternatives are practical.
- [ ] Appropriate reviewer approved the lesson.
- [ ] The lesson has been linked from TODO.md and tutorial graph.md.
- [ ] Status is honest (draft versus published).

---

**Editorial note:** A topic does not require a misleading DFD. Use **DFDs for data movement**, **flowcharts for procedures**, **sequence diagrams for ordered exchanges**, **ERDs for database structure**, **architecture diagrams for components**, and **annotated screenshots for actual software navigation**. A relevant, accurate diagram is more useful than adding one purely for decoration.

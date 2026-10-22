# Tutorial Graph: From Zero to Specialization

**Version:** 0.3 (human skills, hardware, CS and learner-support expansion)  
**Updated:** 2026-10-22  
**Audience:** Complete beginners, including learners with little or no prior computer experience  
**Status:** A living curriculum with 561 standalone Markdown lesson files under `tutorials/`, spanning foundations, DFDs, cross-cutting strands and 37 specialty tracks. An audit of the 558 distinct lesson IDs explicitly named in this graph found matching files in the current tree. This is authorship evidence only: actual software execution, accessibility, specialist review and novice classroom validation remain separate gates.

> **North star:** Take a learner from "I do not know how to use this" to "I understand the wider digital world, can choose a direction, and can independently build something useful in that field."

**v0.3 additions:** [Gap audit](#15-curriculum-gap-audit-what-v02-did-not-yet-adequately-teach) · [Soft skills](#16-soft-skills-are-a-mandatory-parallel-learning-strand) · [Hardware, computer science, and soft-skills specializations](#17-three-additional-specializations-total-now-37) · [Learning operations](#18-make-the-graph-deliver-actual-learning-not-just-headings) · [DFDs](#19-data-flow-diagrams-dfd-curriculum-learning-and-assessment).

## 1. How to read and maintain this graph

This is a **learning dependency graph**, not a fixed classroom timetable. **Soft skills and learning-to-learn practice run in parallel from the beginning; they are not postponed until after technical training.** Every learner first builds digital confidence, completes a shared general foundation, and samples several fields before choosing a specialization.

- **Node** = one small learning module with a concrete outcome.
- **Arrow (A → B)** = learn A before B.
- **Gate** = a practical demonstration of readiness, not just a quiz score.
- **Bridge** = a short prerequisite module that lets someone change fields without restarting.
- **Capstone** = a real-world project completed mostly independently.
- **Status** = planned (no file), drafting, authored (Markdown file exists), technically reviewed, novice-reviewed, validated/published, or needs-update. The graph is the learning map; check each module's canonical `tutorials/<ID>.md` file and QA evidence. File existence does not imply that named software was run or a learner demonstrated mastery.

**Principle:** Never assume a learner already understands a term, a device, a button, a command, or a mathematical symbol. Teach the missing prerequisite without embarrassment.

### The main learner journey

~~~mermaid
flowchart TD
    A["START: No prior knowledge assumed"] --> B["L0: Confidence and device orientation"]
    B --> C["L1: Everyday ICT and digital safety"]
    C --> D["L2: Shared general foundation"]
    D --> E["L3: Try-it-yourself field samplers"]
    E --> F{"Exploration gate: What do I enjoy and understand?"}
    F --> G["Creative and experience paths"]
    F --> H["Software and infrastructure paths"]
    F --> I["Data and intelligent systems paths"]
    F --> J["Business and operations paths"]
    F --> K["Spatial and physical systems paths"]
    G --> L["Specialty capstone"]
    H --> L
    I --> L
    J --> L
    K --> L
    L --> M["Portfolio, communication, ethics and work readiness"]
    M --> N["Work, entrepreneurship, further study or next specialization"]
    N -. "Revisit prerequisites and add new skills" .-> D
~~~

### Five learning levels

| Level | Learner statement | Evidence of progress |
| --- | --- | --- |
| **L0: Confidence** | "I can turn on, navigate and care for a device." | Performs basic tasks with minimal prompting |
| **L1: Digital life** | "I can use common tools safely." | Manages files, messages, searches and documents |
| **L2: General technology** | "I understand major technology ideas." | Explains and demonstrates simple problem-solving, design, data and coding concepts |
| **L3: Exploration** | "I have tried different fields." | Completes small samplers and selects a path for a reason |
| **L4: Specialization** | "I can deliver a practical outcome in one area." | Completes guided work, then a mostly independent capstone |
| **L5: Application** | "I can explain, improve and present my work." | Shows a portfolio, reflects on feedback and can identify next skills |

Levels are **capability bands**, not ages, qualifications, or mandatory time periods. Learners may revisit earlier bands whenever needed.

## 2. The beginner-first teaching contract

For **every** tutorial:

1. **Start from a real-life need.** "How do I send a document?" comes before "What is a protocol?"
2. **Show the result first.** Demonstrate the finished thing before explaining how it works.
3. **One main idea per mini-lesson.** Aim for a 10–20 minute explanation/demo, followed by hands-on practice; split longer topics into smaller lessons.
4. **Explain in plain language.** Introduce technical terms only after a familiar analogy, and give a glossary.
5. **I do → we do → you do.** Demonstrate, practise together, then let the learner attempt a similar task alone.
6. **Check understanding by doing.** Ask learners to demonstrate or teach back, not merely repeat definitions.
7. **Make mistakes safe.** Include a common-error example and recovery steps. Never use shame as a teaching method.
8. **Offer a slower route.** Add a recap, simpler example and prerequisite link for anyone who struggles.
9. **Make it accessible.** Use readable screenshots, captions, keyboard alternatives, modest data usage and downloadable/offline-friendly materials where practical.
10. **Use local and relatable examples.** A school, shop, farm, hospital, household budget or small business is more memorable than an abstract corporation.
11. **Teach safe and ethical practice.** Explain privacy, permission, copyright, accuracy and AI limitations when relevant.
12. **Never confuse completion with mastery.** A learner is ready to advance when they can perform the essential task independently, explain it in their own words and repeat it on a slightly different example.

### Required structure of an actual lesson

**Lesson metadata:** ID · title · level · prerequisites · estimated practice time · required device/tools · offline alternative · status.

**Lesson body:** Why it matters → what we will make/do → what the learner needs → short vocabulary → demonstration → guided practice → independent challenge → expected result → troubleshooting → recap → prerequisite recovery links → next lessons.

**Mastery check:** Include one simple practical task, one variation of that task, and one question asking *why* the steps work. Learners who need repetition should receive a different practice example, not the same test forever.

### Accessibility and access constraints

- **Phone-first where possible:** L0–L3 should offer mobile-friendly activities, with a clear note when a laptop is required.
- **Low bandwidth:** Prefer compressed images, text transcripts, small datasets and downloadable exercises.
- **Cost:** Prefer free tools and free tiers; label any paid, metered, account-required, or hardware-dependent steps before a learner begins.
- **Language:** Use simple English first; add optional local-language glossaries, voice explanations and translated examples after expert review.
- **Different starting points:** Allow learners who already have demonstrated skills to skip completed foundations, while preserving prerequisites for advanced modules.

## 3. L0: Start with confidence, not technical jargon

**Entry requirement:** None. A borrowed device or a supervised demonstration is enough to begin.

**All seven L0 modules authored as Markdown:** [Z01: What is technology?](tutorials/Z01.md) → [Z02: Device parts](tutorials/Z02.md) → [Z03: Navigation](tutorials/Z03.md) → [Z04: Touch, type, click and scroll](tutorials/Z04.md) → [Z05: Apps, files and folders](tutorials/Z05.md) → [Z06: Practice without fear](tutorials/Z06.md) → [ZG: Level 0 practical gate](tutorials/ZG.md). Each has explanations, diagrams, examples, accessible alternatives, independent exercises and assessments. **Written curriculum is complete; beginner classroom validation remains pending.** ZG's observed device mastery gate cannot be satisfied solely by a paper simulation.

| ID | Mini-module | Learner can... |
| --- | --- | --- |
| **Z01** | What is technology? | Identify technology in everyday life without equating everything with coding |
| **Z02** | Meet a phone and computer | Point out screen, keyboard, mouse/touchpad, ports, charger and buttons |
| **Z03** | Turn on, unlock and navigate | Open, close and switch between basic apps safely |
| **Z04** | Touch, type, click and scroll | Enter text, use a cursor, correct an error and find basic settings |
| **Z05** | What are apps and files? | Distinguish app, document, image, video and folder |
| **Z06** | Practice without fear | Repeat a simple task and recover from a common mistake |
| **ZG** | **L0 practical gate** | Open a device, write a short note, save it and find it again |

**Dependency:** Z01 → Z02 → Z03 → Z04 → Z05 → Z06 → ZG.  
**Recovery:** If touch/mouse use is unfamiliar, repeat Z04 with larger targets and shorter tasks.

## 4. L1: Essential ICT for everyday life

**Prerequisite:** ZG.

**Authored Level 1 lessons:** [I01: Files, Folders and Storage](tutorials/I01.md) → [I02: Internet, Wi-Fi and Mobile Data](tutorials/I02.md) → [I03: Browsers and Useful Searches](tutorials/I03.md) → [I04: Accounts, Passwords and Verification](tutorials/I04.md) → [I05: Email, Messaging and Netiquette](tutorials/I05.md) → [I06: Documents and Typing](tutorials/I06.md) → [I07: Spreadsheets in Daily Life](tutorials/I07.md) → [I08: Presentations, Images and PDFs](tutorials/I08.md) → [I09: Forms, Downloads and Online Services](tutorials/I09.md) → [I10: Scams, Privacy and Digital Footprints](tutorials/I10.md) → [I11: Collaboration and Digital Organization](tutorials/I11.md) → [IG: Level 1 Practical Gate](tutorials/IG.md). The full written Level 1 pathway is now authored. **Beginner classroom, live device/provider testing and practical-gate validation remain outstanding.**

| ID | Mini-module | Learner can... |
| --- | --- | --- |
| **I01** | Files, folders and storage | Create, rename, find, move and back up a file |
| **I02** | Internet, Wi-Fi and mobile data | Connect, recognize connectivity issues and understand data costs |
| **I03** | Browsers and useful searches | Search, navigate websites and compare sources |
| **I04** | Accounts, passwords and verification | Protect accounts with strong passwords and multifactor authentication |
| **I05** | Email, messaging and netiquette | Send an email with a suitable subject and attachment |
| **I06** | Documents and typing | Create and format a useful one-page document |
| **I07** | Spreadsheets in daily life | Enter rows, columns, simple sums and a basic budget |
| **I08** | Presentations, images and PDFs | Create a short presentation and share a PDF |
| **I09** | Forms, downloads and online services | Fill forms carefully and distinguish safe from suspicious downloads |
| **I10** | Scams, privacy and digital footprints | Recognize common phishing signs and set sensible privacy choices |
| **I11** | Collaboration and digital organization | Name files clearly, organize work and share access appropriately |
| **IG** | **L1 practical gate** | Create a budget sheet and document, send them safely, and explain how to retrieve them |

**Suggested order:** I01 → I02 → I03 → I04 → I05 → I06 → I07 → I08 → I09 → I10 → I11 → IG.

Do not require paid office software. Use whichever free or already-available tool provides the required learning outcome.

## 5. L2: Shared general foundation

Everyone should understand these ideas before specializing; they are taught **conceptually and practically**, not as advanced university courses.

**Authored Level 2 lessons:** [F01: Problems and Step-by-Step Thinking](tutorials/F01.md) → [F02: Patterns, Logic and Decisions](tutorials/F02.md) → [F03: Practical Numeracy](tutorials/F03.md) → [F04: Data Literacy](tutorials/F04.md) → [F05: How Software Works](tutorials/F05.md) → [F06: Internet, Websites and APIs](tutorials/F06.md) → [F07: Beginner Programming Logic](tutorials/F07.md) → [F08: Visual Communication and Design](tutorials/F08.md) → [F09: Users, Products and Customer Needs](tutorials/F09.md) → [F10: AI Awareness and Responsible Use](tutorials/F10.md) → [F11: Money and Business Fundamentals](tutorials/F11.md) → [F12: Research, Communication and Teamwork](tutorials/F12.md) → [FG: Level 2 Practical Gate](tutorials/FG.md). The full written Level 2 pathway is authored. **Beginner classroom and practical-gate validation remain outstanding.**

| ID | Mini-module | Core idea | Tiny practical task |
| --- | --- | --- | --- |
| **F01** | Problems and step-by-step thinking | Decompose problems; sequence actions | Write instructions for making tea |
| **F02** | Patterns, logic and decisions | Conditions, repetition and cause/effect | Make a simple decision chart |
| **F03** | Practical numeracy | Fractions, percentages, ratios, units | Calculate a shop discount |
| **F04** | Data literacy | Data types, rows, columns, errors, charts | Clean and graph five sales entries |
| **F05** | How software works | Input → process → output; apps vs operating systems | Explain an ATM workflow |
| **F06** | Internet, websites and APIs | Client, server and request/response in simple terms | Trace what happens when opening a page |
| **F07** | Beginner programming logic | Variables, conditions, loops and functions | Use blocks or pseudocode for a simple task |
| **F08** | Visual communication and design | Layout, contrast, hierarchy, accessibility | Improve a confusing notice |
| **F09** | Users, products and customer needs | Identify problems before building solutions | Interview someone about a frustrating task |
| **F10** | AI awareness and responsible use | Model vs rule, errors, bias, privacy, verification | Check an AI answer against reliable material |
| **F11** | Money and business fundamentals | Costs, revenue, profit, value and risk | Calculate profit on a small sale |
| **F12** | Research, communication and teamwork | Reliable sources, concise writing and feedback | Present a finding in three slides |
| **FG** | **L2 practical gate** | Explain and connect the ideas | Propose a simple tool or service with a process, sample data and mock-up |

**Core dependencies (not an unnecessarily rigid linear sequence):**

- ZG + IG → F01, F03, F08, F09, F12.
- F01 → F02 → F05 → F06; F02 + F05 → F07.
- F03 + I07 → F04 → F10.
- F09 + F03 → F11.
- F04 + F07 + F08 + F09 + F10 + F11 + F12 → FG, along with F01–F06.

A learner may study independent modules side by side; the **gate** verifies the combined foundation.

## 6. L3: Explore before selecting a career or specialty

**Prerequisite:** FG. This is the field-sampling stage: short, practical experiences, **not** full professional training.

**Authored Level 3 samplers:** [E01: Web Development](tutorials/E01.md) → [E02: Software Development](tutorials/E02.md) → [E03: Data Analysis](tutorials/E03.md) → [E04: Graphic and Visual Design](tutorials/E04.md) → [E05: Artificial Intelligence](tutorials/E05.md) → [E06: Business and Entrepreneurship](tutorials/E06.md) → [E07: Cybersecurity](tutorials/E07.md) → [E08: Networks and Cloud](tutorials/E08.md) → [E09: Mobile Applications](tutorials/E09.md) → [E10: Maps and Environmental Data](tutorials/E10.md) → [E11: Media and Content Production](tutorials/E11.md) → [E12: Hardware and Automation](tutorials/E12.md) → [E13: Office and Digital Operations](tutorials/E13.md) → [EG: Exploration Decision](tutorials/EG.md). The full written Level 3 exploration sequence is authored. **Classroom and guided-career validation remain outstanding.**

| ID | Field sampler | First thing to build or do | Connects to |
| --- | --- | --- | --- |
| **E01** | Web development | A simple personal page | WEB, UX |
| **E02** | Software development | A calculator or checklist in blocks/pseudocode | SDE, MOB |
| **E03** | Data analysis | Clean a tiny dataset and produce a chart | DAN, DSC |
| **E04** | Graphic and visual design | A readable flyer or logo concept | GRA, UX, MED |
| **E05** | Artificial intelligence | Draft, test and fact-check a useful AI workflow | AIA, MLE |
| **E06** | Business and entrepreneurship | Turn a local problem into a small value proposition | BUS, MKT, PM |
| **E07** | Cybersecurity | Identify risks in a fictional account/scam example | SEC |
| **E08** | Networks and cloud | Draw how devices connect to a website | NET |
| **E09** | Mobile applications | Sketch a phone app and test a clickable prototype | MOB, UX |
| **E10** | Maps and environmental data | Mark locations and interpret a thematic map | GEO |
| **E11** | Media and content production | Edit a short educational clip | MED, GRA |
| **E12** | Hardware and automation | Simulate a switch and sensor | IOT |
| **E13** | Office and digital operations | Prepare a basic digital record and workflow | OPS |
| **EG** | **Exploration decision** | Explain two areas of interest and pick a first specialization | All paths |

Learners should **sample every broad family**, but need not complete all 13 samplers. A reasonable minimum for EG is E01, E03, E04, E05, E06, E07 plus **two additional** samplers of their choice, followed by a guided career conversation. Encourage more exploration for undecided learners; do not force a premature choice.

### Exploration decision guide

Ask: **What problem do you enjoy solving?** **What do you prefer doing: explaining, designing, analyzing, building, supporting or selling?** **What device/internet access do you have?** **What kind of project can you realistically practise?** Choose one primary track and one optional complementary track. Learners may switch tracks using prerequisite bridges.

## 7. L4: Specialization map

**v0.3 note:** Three additional specializations (HWS, CSC, SFT) are detailed in Sections 16–17, bringing the current catalogue to **37 tracks**. The soft-skills strand is also embedded across all learning levels.

All specializations start after **FG + EG**. The "extra prerequisite" column is the track-specific bridge or knowledge to acquire **before the indicated module**, not an excuse to refuse admission. Paths are suggested orders, not promises of employment.

### Track index and prerequisites

| Track | Specialty | Extra prerequisite / bridge | Capstone outcome |
| --- | --- | --- | --- |
| **WEB** | Web development | E01; F07 reinforced | Responsive website with a working feature |
| **SDE** | Software engineering | E02; F07 reinforced | Tested utility or small service |
| **MOB** | Mobile app development | WEB02 or SDE02 | Usable PWA or mobile app prototype |
| **DAN** | Data analysis and BI | E03; F03–F04 reinforced | Insight report with charts/dashboard |
| **DSC** | Data science | DAN02 + DAN04 + SDE02 (Python) | Reproducible data investigation |
| **MLE** | Machine learning | DSC02 + DSC03; maths bridge where needed | Evaluated prediction model |
| **AIA** | Applied AI and generative AI | E05; SDE02 for coding-based modules | Evaluated AI-assisted workflow/app |
| **GRA** | Graphic design and visual communication | E04 | Brand kit and communication campaign |
| **UX** | UI/UX and product design | E04 or E09 | Usability-tested interactive prototype |
| **BUS** | Business development and entrepreneurship | E06; F11 reinforced | Validated business plan and pilot |
| **MKT** | Digital marketing and sales | E06 or E11 | Campaign with measured results |
| **PM** | Product and project management | E06; F09 reinforced | Product brief, roadmap and delivery plan |
| **SEC** | Cybersecurity fundamentals | E07; NET01 before network labs | Authorized security assessment in a safe lab |
| **NET** | Networking, cloud and operations | E08; basic command line bridge | Documented deployment and recovery exercise |
| **GEO** | GIS, remote sensing and mapping | E10; F04 reinforced | Evidence-based map and spatial report |
| **MED** | Video, audio and digital media | E11 | Accessible short media project |
| **IOT** | Hardware, sensors and automation | E12; F07 reinforced | Simulated or physical sensor prototype |
| **OPS** | Office productivity and digital administration | E13; I06–I08 reinforced | Functional digital office workflow |
| **HWS** | Computer hardware and technical support | ZG + IG + NET01 | Diagnosed, documented device-service case |
| **CSC** | Computer science fundamentals | F02 + F03 + SDE02 | Tested algorithm and performance explanation |
| **SFT** | Soft skills, communication and leadership | Introduced at L0; advanced path after SFT-G3 | Facilitated team/client project |

### WEB: Web development

- **WEB01:** Web page anatomy, HTML and semantic structure.
- **WEB02:** CSS, mobile-friendly layout and accessibility.
- **WEB03:** JavaScript basics and interactive pages.
- **WEB04:** Forms, validation and browser debugging.
- **WEB05:** Backend concepts, HTTP APIs, databases and authentication basics.
- **WEB06:** Git, version control, testing, deployment and maintenance.
- **WEB-C:** Capstone: publish a responsive service site with one working, tested workflow.

**Prerequisite chain:** E01 + F07 → WEB01 → WEB02 → WEB03 → WEB04 → WEB05 → WEB06 → WEB-C.

### SDE: Software development and engineering

**Authored Markdown lessons:** [SDE01](tutorials/SDE01.md) → [SDE02](tutorials/SDE02.md) → [SDE03](tutorials/SDE03.md) → [SDE04](tutorials/SDE04.md) → [SDE05](tutorials/SDE05.md) → [SDE06](tutorials/SDE06.md) → [SDE-C](tutorials/SDE-C.md) → [SDE-T01](tutorials/SDE-T01.md) → [SDE-T02](tutorials/SDE-T02.md) → [SDE-T03](tutorials/SDE-T03.md) → [SDE-T04](tutorials/SDE-T04.md) → [SDE-T05](tutorials/SDE-T05.md). Each is a written teaching resource pending real learner and named-tool validation; graph nodes below show the intended scope.


- **SDE01:** Problem statements, flowcharts, pseudocode and testing ideas.
- **SDE02:** First language: Python or JavaScript; variables, functions and debugging.
- **SDE03:** Data structures, file handling, packages and code organization.
- **SDE04:** Git, automated tests, documentation and code review.
- **SDE05:** APIs, databases, errors and security basics.
- **SDE06:** Requirements, simple architecture and maintainability.
- **SDE-C:** Capstone: build a useful, documented, tested application.

**Chain:** E02 + F07 → SDE01 → SDE02 → SDE03 → SDE04 → SDE05 → SDE06 → SDE-C.

### MOB: Mobile application development

- **MOB01:** Mobile users, touch patterns and platform options.
- **MOB02:** Navigation, forms, responsive layout and accessibility.
- **MOB03:** App state, local storage, APIs and errors.
- **MOB04:** Offline behaviour, privacy, performance and device testing.
- **MOB05:** Packaging, release requirements and maintenance (PWA/Android as appropriate).
- **MOB-C:** Capstone: build and test a practical phone-based workflow.

**Chain:** E09 + (WEB02 or SDE02) → MOB01 → MOB02 → MOB03 → MOB04 → MOB05 → MOB-C.


**Authored new pathway:** [MOB01](tutorials/MOB01.md) → [MOB02](tutorials/MOB02.md) → [MOB03](tutorials/MOB03.md) → [MOB04](tutorials/MOB04.md) → [MOB05](tutorials/MOB05.md) → [MOB-C](tutorials/MOB-C.md).

**Authored tool labs:** [MOB-T01: Chrome DevTools PWA](tutorials/MOB-T01.md) · [MOB-T02: Capacitor](tutorials/MOB-T02.md) · [MOB-T03: Android Studio](tutorials/MOB-T03.md). Original roadmap bridge WEB02/SDE02 remains planned; introductory E09/UX modules serve as interim foundations, not equivalent evidence of missing module completion. Device and signing tests pending.


### DAN: Data analysis and business intelligence

- **DAN01:** Good questions, data collection, quality and ethics.
- **DAN02:** Spreadsheet formulas, cleaning, filtering and pivots.
- **DAN03:** Charts, storytelling and dashboards.
- **DAN04:** Descriptive statistics, sampling and misleading comparisons.
- **DAN05:** SQL basics and relational data.
- **DAN06:** Reproducible reporting and business recommendations.
- **DAN-C:** Capstone: produce a documented analysis with actionable findings.

**Chain:** E03 + F04 → DAN01 → DAN02 → DAN03 → DAN04 → DAN05 → DAN06 → DAN-C.

**Authored DAN sequence:** [DAN01](tutorials/DAN01.md) → [DAN02](tutorials/DAN02.md) → [DAN03](tutorials/DAN03.md) → [DAN04](tutorials/DAN04.md) → [DAN05](tutorials/DAN05.md) → [DAN06](tutorials/DAN06.md) → [DAN-C](tutorials/DAN-C.md). The full written DAN specialization is authored; live learner/stakeholder validation remains outstanding.

### DSC: Data science

- **[DSC01](tutorials/DSC01.md):** Python notebooks and reproducible environments.
- **[DSC02](tutorials/DSC02.md):** Data manipulation with tables/dataframes and missing values.
- **[DSC03](tutorials/DSC03.md):** Probability, distributions, sampling and statistical inference.
- **[DSC04](tutorials/DSC04.md):** Exploratory analysis, visualizations and hypotheses.
- **[DSC05](tutorials/DSC05.md):** Experiments, causality cautions, validation and reporting.
- **[DSC-C](tutorials/DSC-C.md):** Capstone: complete a reproducible investigation using an openly usable dataset.

**Chain:** DAN02 + DAN04 + SDE02 → DSC01 → DSC02 → DSC03 → DSC04 → DSC05 → DSC-C.

**Authored DSC sequence:** The six linked Markdown lessons and capstone specification are authored. Field data collection, environment execution and independent novice-review evidence remain pending; prerequisites that are still roadmap-only must be taught or demonstrated before DSC entry.

### MLE: Machine learning

- **MLE01:** Learning from examples, labels and basic algorithms.
- **MLE02:** Train/validation/test splits, leakage, baselines and metrics.
- **MLE03:** Features, preprocessing and pipelines.
- **MLE04:** Supervised and unsupervised approaches and error analysis.
- **MLE05:** Responsible deployment, monitoring and model drift.
- **MLE-C:** Capstone: compare a baseline and model with a documented evaluation.

**Chain:** DSC02 + DSC03 → MLE01 → MLE02 → MLE03 → MLE04 → MLE05 → MLE-C.


**Authored pathway:** [MLE01](tutorials/MLE01.md) → [MLE02](tutorials/MLE02.md) → [MLE03](tutorials/MLE03.md) → [MLE04](tutorials/MLE04.md) → [MLE05](tutorials/MLE05.md) → [MLE-C](tutorials/MLE-C.md).

**Authored ML tool labs:** [MLE-T01: scikit-learn](tutorials/MLE-T01.md) · [MLE-T02: Orange Data Mining](tutorials/MLE-T02.md). **Now authored:** [MLE-T03: KNIME Analytics Platform](tutorials/MLE-T03.md). MLE-T01's teaching script has a documented local scikit-learn 1.8.0 execution; real classroom training and independent model audits remain pending.


### AIA: Applied AI, generative AI and AI systems

- **AIA01:** What AI can and cannot do; rule systems vs trained models.
- **AIA02:** Prompts, structured tasks, grounding and human review.
- **AIA03:** Data privacy, hallucinations, bias, copyright and safe use.
- **AIA04:** AI APIs/local models, retrieval and basic integration (**requires SDE02**).
- **AIA05:** Evaluation, failure cases, cost, security and monitoring.
- **AIA-C:** Capstone: an AI-assisted tool with test cases, limitations and human fallback.

**Chain:** E05 + F10 → AIA01 → AIA02 → AIA03; SDE02 + AIA03 → AIA04 → AIA05 → AIA-C. Learners may finish a **non-coding AI literacy route** at AIA03 without needing SDE02.

**Authored AIA sequence:** [AIA01](tutorials/AIA01.md) → [AIA02](tutorials/AIA02.md) → [AIA03](tutorials/AIA03.md) → [AIA04](tutorials/AIA04.md) → [AIA05](tutorials/AIA05.md) → [AIA-C](tutorials/AIA-C.md). The full written AIA specialization is authored; live model/system validation remains outstanding.

### GRA: Graphic design and visual communication

- **GRA01:** Composition, hierarchy, contrast and spacing.
- **GRA02:** Typography, colour and accessible legibility.
- **GRA03:** Raster vs vector graphics, image size and file formats.
- **GRA04:** Practical tools, editing, layouts and reusable templates.
- **GRA05:** Identity systems, branding, feedback and export for print/screens.
- **GRA-C:** Capstone: produce a consistent identity pack and three real-use designs.

**Chain:** E04 + F08 → GRA01 → GRA02 → GRA03 → GRA04 → GRA05 → GRA-C.


**Authored GRA sequence:** [GRA01](tutorials/GRA01.md) → [GRA02](tutorials/GRA02.md) → [GRA03](tutorials/GRA03.md) → [GRA04](tutorials/GRA04.md) → [GRA05](tutorials/GRA05.md) → [GRA-C](tutorials/GRA-C.md).

**Authored graphic tools:** [GRA-T01](tutorials/GRA-T01.md) · [GRA-T02](tutorials/GRA-T02.md) · [GRA-T03](tutorials/GRA-T03.md) · [GRA-T04](tutorials/GRA-T04.md) · [GRA-T05](tutorials/GRA-T05.md) · [GRA-T06](tutorials/GRA-T06.md). All are Markdown authored; real use/novice assessment pending.

### UX: User experience and interface design

- **UX01:** User needs, interviews and observation.
- **UX02:** User journeys, task flows and information architecture.
- **UX03:** Wireframes, prototypes and design systems.
- **UX04:** Accessibility, mobile usability and readable content.
- **UX05:** Usability tests, findings and iteration.
- **UX-C:** Capstone: redesign a problematic workflow and test a prototype.

**Chain:** (E04 or E09) + F09 → UX01 → UX02 → UX03 → UX04 → UX05 → UX-C.


**Authored UX sequence:** [UX01](tutorials/UX01.md) → [UX02](tutorials/UX02.md) → [UX03](tutorials/UX03.md) → [UX04](tutorials/UX04.md) → [UX05](tutorials/UX05.md) → [UX-C](tutorials/UX-C.md).

**Authored UX tool labs:** [UX-T01](tutorials/UX-T01.md) · [UX-T02](tutorials/UX-T02.md) · [UX-T03](tutorials/UX-T03.md) · [UX-T04](tutorials/UX-T04.md). Real user studies and accessibility performance remain pending; fictional examples are not measured findings.

### BUS: Business development and entrepreneurship

- **BUS01:** Discover and validate a real customer problem.
- **BUS02:** Market, alternatives, customers and competitor research.
- **BUS03:** Value proposition, business model and simple economics.
- **BUS04:** Pricing, cash flow, records, risk and relevant compliance basics.
- **BUS05:** Sales conversations, negotiation, service and ethical growth.
- **BUS06:** Pilot, measure outcomes, learn and adapt.
- **BUS-C:** Capstone: run a small evidence-based business validation pilot.

**Chain:** E06 + F11 → BUS01 → BUS02 → BUS03 → BUS04 → BUS05 → BUS06 → BUS-C.

**Authored BUS sequence:** [BUS01](tutorials/BUS01.md) → [BUS02](tutorials/BUS02.md) → [BUS03](tutorials/BUS03.md) → [BUS04](tutorials/BUS04.md) → [BUS05](tutorials/BUS05.md) → [BUS06](tutorials/BUS06.md) → [BUS-C](tutorials/BUS-C.md). The full written BUS specialization is authored; live customer/pilot validation remains outstanding.

### MKT: Digital marketing and sales

- **MKT01:** Audience, positioning and clear messages.
- **MKT02:** Content planning, storytelling and visual assets.
- **MKT03:** Website discovery, search basics and social distribution.
- **MKT04:** Reach, conversion, attribution and respectful analytics.
- **MKT05:** Campaign tests, budgeting, reporting and improvement.
- **MKT-C:** Capstone: run or simulate a measurable marketing campaign.

**Chain:** (E06 or E11) + F09 → MKT01 → MKT02 → MKT03 → MKT04 → MKT05 → MKT-C.


**Authored pathway:** [MKT01](tutorials/MKT01.md) → [MKT02](tutorials/MKT02.md) → [MKT03](tutorials/MKT03.md) → [MKT04](tutorials/MKT04.md) → [MKT05](tutorials/MKT05.md) → [MKT-C](tutorials/MKT-C.md).

**Authored software tool labs:** [MKT-T01: Canva](tutorials/MKT-T01.md) · [MKT-T02: Meta Business Suite](tutorials/MKT-T02.md) · [MKT-T03: Google Search Console](tutorials/MKT-T03.md) · [MKT-T04: Google Analytics 4](tutorials/MKT-T04.md). All campaign metrics used for practice are synthetic; live permissions, ethical analytics and account-specific menus must be verified.


### PM: Product and project management

- **PM01:** Product goals, users and problem definition.
- **PM02:** Scope, requirements, prioritization and trade-offs.
- **PM03:** Milestones, roles, team communication and risk.
- **PM04:** Feedback, quality, experiments and progress reporting.
- **PM05:** Release planning, documentation and continuous improvement.
- **PM-C:** Capstone: plan and coordinate a small demonstrable product delivery.

**Chain:** E06 + F09 → PM01 → PM02 → PM03 → PM04 → PM05 → PM-C.


**Authored pathway:** [PM01](tutorials/PM01.md) → [PM02](tutorials/PM02.md) → [PM03](tutorials/PM03.md) → [PM04](tutorials/PM04.md) → [PM05](tutorials/PM05.md) → [PM-C](tutorials/PM-C.md).

**Software labs:** [PM-T01](tutorials/PM-T01.md) · [PM-T02](tutorials/PM-T02.md) · [PM-T03](tutorials/PM-T03.md). Real board/account access and real user validations remain separate gates.

### SEC: Cybersecurity and digital defence

**Authored Markdown lessons:** [SEC01](tutorials/SEC01.md) → [SEC02](tutorials/SEC02.md) → [SEC03](tutorials/SEC03.md) → [SEC04](tutorials/SEC04.md) → [SEC05](tutorials/SEC05.md) → [SEC-C](tutorials/SEC-C.md). Each is a written teaching resource pending real learner and named-tool validation; graph nodes below show the intended scope.


- **SEC01:** Threats, assets, passwords, access and backups.
- **SEC02:** Operating systems, networks and common attack surfaces.
- **SEC03:** Safe configurations, patching and basic logs.
- **SEC04:** Web application risk, secure coding principles and testing concepts.
- **SEC05:** Incident reporting, recovery, ethics and authorization.
- **SEC-C:** Capstone: document and improve security in a deliberately created **authorized** lab.

**Chain:** E07 + I10 → SEC01; NET01 + SEC01 → SEC02 → SEC03 → SEC04 → SEC05 → SEC-C. **Never** practise intrusion or scanning against systems without authorization.

### NET: Networking, cloud and digital infrastructure

- **NET01:** Devices, routers, IP addresses and DNS with visual models.
- **NET02:** Operating systems, terminals and file permissions.
- **NET03:** Servers, hosting, cloud services and basic costs.
- **NET04:** Backups, deployments, monitoring and troubleshooting.
- **NET05:** Version control, automation and introductory DevOps.
- **NET-C:** Capstone: deploy a safe sample service and document backup/recovery.

**Chain:** E08 + F06 → NET01 → NET02 → NET03 → NET04 → NET05 → NET-C.


**Authored new pathway:** [NET01](tutorials/NET01.md) → [NET02](tutorials/NET02.md) → [NET03](tutorials/NET03.md) → [NET04](tutorials/NET04.md) → [NET05](tutorials/NET05.md) → [NET-C](tutorials/NET-C.md).

**Authored tool labs:** [NET-T01: Network diagnostics](tutorials/NET-T01.md) · [NET-T02: Wireshark](tutorials/NET-T02.md) · [NET-T03: Linux terminal](tutorials/NET-T03.md) · [NET-T04: Docker](tutorials/NET-T04.md) · [NET-T05: Health checks and logs](tutorials/NET-T05.md). All network activity is scoped to authorized devices. Live tool and restore verification remain pending.


### GEO: GIS, satellite imagery and geospatial analysis

- **GEO01:** Maps, scale, coordinates, layers and projections.
- **GEO02:** Collecting location data and assessing accuracy.
- **GEO03:** GIS software, vector/raster data and map layouts.
- **GEO04:** Spatial queries, buffers, area and distance calculations.
- **GEO05:** Remote sensing basics, imagery dates, clouds and interpretation.
- **GEO06:** Map storytelling, uncertainty, consent and spatial ethics.
- **GEO-C:** Capstone: answer a local planning, environment or service question with a map and reproducible method.

**Chain:** E10 + F04 → GEO01 → GEO02 → GEO03 → GEO04 → GEO05 → GEO06 → GEO-C.


**Authored GEO sequence:** [GEO01](tutorials/GEO01.md) → [GEO02](tutorials/GEO02.md) → [GEO03](tutorials/GEO03.md) → [GEO04](tutorials/GEO04.md) → [GEO05](tutorials/GEO05.md) → [GEO06](tutorials/GEO06.md) → [GEO-C](tutorials/GEO-C.md).

**Practical tool labs authored:** [GEO-T01](tutorials/GEO-T01.md) (OpenStreetMap), [GEO-T02](tutorials/GEO-T02.md) (Google Earth Pro), [GEO-T03](tutorials/GEO-T03.md) (QGIS CSV and layout). [GEO-T04: QGIS Processing: Buffer, Dissolve and Clip](tutorials/GEO-T04.md) · [GEO-T05: Copernicus Browser: Sentinel-2 and NDVI](tutorials/GEO-T05.md) · [GEO-T06: QGIS Raster Calculator: Safe NDVI](tutorials/GEO-T06.md) · [GEO-T07: Earth Engine: First NDVI Script](tutorials/GEO-T07.md) · [GEO-T08: PostGIS: Spatial Distance Queries](tutorials/GEO-T08.md). All eight GEO tool labs are now authored; classroom, live software and independent coordinate/imagery verification remain pending.

### MED: Digital media, video and audio production

- **MED01:** Audience, story and storyboard.
- **MED02:** Basic shooting, audio, lighting and consent.
- **MED03:** Editing clips, images, audio and transitions.
- **MED04:** Captions, accessible exports and file optimization.
- **MED05:** Publication, attribution and feedback.
- **MED-C:** Capstone: publish a short tutorial with clear audio, captions and credits.

**Chain:** E11 + F08 → MED01 → MED02 → MED03 → MED04 → MED05 → MED-C.


**Authored MED complete chain:** [MED01](tutorials/MED01.md) → [MED02](tutorials/MED02.md) → [MED03](tutorials/MED03.md) → [MED04](tutorials/MED04.md) → [MED05](tutorials/MED05.md) → [MED-C](tutorials/MED-C.md). **Authored MED labs:** [MED-T01: Phone camera](tutorials/MED-T01.md) · [MED-T02: Audacity](tutorials/MED-T02.md) · [MED-T03: Kdenlive / Shotcut](tutorials/MED-T03.md) · [MED-T04: OBS Studio](tutorials/MED-T04.md) · [MED-T05: DaVinci Resolve](tutorials/MED-T05.md). Real filming, accessibility, export and learner QA pending.

### IOT: Hardware, sensors and introductory automation

- **IOT01:** Electricity, components and safe handling at a basic level.
- **IOT02:** Switches, inputs, outputs and block diagrams.
- **IOT03:** Simple microcontroller or simulator programming.
- **IOT04:** Sensors, readings, calibration and reliability.
- **IOT05:** Basic automation logic, documentation and testing.
- **IOT-C:** Capstone: simulate or build a low-voltage, safely supervised sensor alert.

**Chain:** E12 + F07 → IOT01 → IOT02 → IOT03 → IOT04 → IOT05 → IOT-C. Use simulations when equipment is unavailable; never require work with mains electricity.

### OPS: Digital office and administrative operations

- **OPS01:** Fast, accurate typing and digital correspondence.
- **OPS02:** Documents, forms, PDFs, templates and file naming.
- **OPS03:** Spreadsheets, reconciliations and simple reports.
- **OPS04:** Schedules, meetings, collaboration and task tracking.
- **OPS05:** Records, permissions, backups and confidentiality.
- **OPS-C:** Capstone: create and demonstrate a repeatable digital office process.

**Chain:** E13 + IG → OPS01 → OPS02 → OPS03 → OPS04 → OPS05 → OPS-C.


**Authored OPS sequence:** [OPS01](tutorials/OPS01.md) → [OPS02](tutorials/OPS02.md) → [OPS03](tutorials/OPS03.md) → [OPS04](tutorials/OPS04.md) → [OPS05](tutorials/OPS05.md) → [OPS-C](tutorials/OPS-C.md).

**OPS tool labs:** [OPS-T01](tutorials/OPS-T01.md) · [OPS-T02](tutorials/OPS-T02.md) · [OPS-T03](tutorials/OPS-T03.md). Fictitious receipts, unsent mail drafts and uncreated calendar invitations must not be reported as live records.


## 8. Cross-track bridges and specialization pathways

These are **permitted learning transitions**, not required careers. They show why a graph is more useful than independent course lists.

~~~mermaid
flowchart LR
    DAN["Data analysis"] --> DSC["Data science"]
    SDE["Programming foundation"] --> DSC
    DSC --> MLE["Machine learning"]
    SDE --> AIA["Applied AI integration"]
    MLE --> AIA
    GRA["Graphic design"] --> UX["UI/UX"]
    UX --> WEB["Web development"]
    WEB --> MOB["Mobile apps"]
    BUS["Business development"] --> MKT["Digital marketing"]
    BUS --> PM["Product management"]
    NET["Networking"] --> SEC["Cybersecurity"]
    NET --> WEB
    DAN --> GEO["GIS analysis"]
    GEO --> DSC
    GRA --> MED["Media production"]
    SDE --> IOT["Automation"]
~~~

**Bridge rules:**

- **Data analyst → data scientist:** Take SDE02 (Python), DSC01–DSC03; do not repeat beginner spreadsheets.
- **Data scientist → ML:** Complete model evaluation and leakage fundamentals before claiming ML competence.
- **Graphic designer → UI/UX:** Add user research, task flows and usability tests.
- **UI/UX → web builder:** Add HTML/CSS, programming and deployment.
- **Business founder → digital marketer:** Add content, analytics, attribution and campaign experiments.
- **Web developer → mobile:** Add platform patterns, device storage, offline constraints and release workflow.
- **GIS analyst → data scientist:** Add Python, statistics and reproducibility; reuse spatial-data experience.
- **IT support/networking → cybersecurity:** Add safe configurations, logs, authorization and incident response.
- **Non-programmer → AI builder:** Start with AI literacy; learn SDE02 before API integration.

A specialization does not automatically grant another specialty's capstone. Bridge students must demonstrate the destination skills.

## 9. Assessments, portfolio and learner support

### Assessment rules

1. **At entry:** Observe skills kindly; don't use a high-pressure written exam on a learner who has never used a keyboard.
2. **After every mini-module:** One supported practice and one independent variation.
3. **At every level gate:** The learner demonstrates a practical outcome and explains the key idea.
4. **If blocked:** Diagnose the missing prerequisite, link to a recovery lesson and retry with a new example.
5. **At specialization capstone:** Require a usable artefact, a simple README or explanation, evidence of testing, and a brief reflection on limitations.
6. **A week or more later, when feasible:** Try a short recall or reuse activity to check that the skill lasts.
7. **Document evidence:** Record completion as **attempted / needs-practice / demonstrated**. Do not award mastery for clicking "next."

### Recommended beginner practice projects

| Stage | Example |
| --- | --- |
| L0 | Save and reopen a note about a personal goal |
| L1 | Make a family or shop budget and send it as an attachment |
| L2 | Explain and sketch a simple digital queue or stock-record process |
| L3 | Produce a sample page, flyer, chart and customer problem statement |
| WEB/SDE/MOB | A small community-service directory or task tracker |
| DAN/DSC/MLE | Analyze a clear, non-sensitive dataset and explain uncertainty |
| AIA | A question-answering assistant that cites its approved materials and admits uncertainty |
| GRA/UX/MED | Create and test an accessible communication or learning resource |
| BUS/MKT/PM | Validate and present a simple local service idea |
| SEC/NET/OPS | Document safe configurations, backups, permissions and recovery |
| GEO/IOT | Map a practical local issue or simulate an environmental sensor |

**Privacy rule:** Use invented, consented or appropriately licensed data. Never require real ID numbers, children's personal information, passwords or sensitive client records for demonstrations.

## 10. Publishing workflow: turn graph nodes into real tutorials

### Tutorial IDs and locations

Use **stable IDs** even if titles change. Proposed locations:

~~~text
tutorials/
  Z01-what-is-technology/README.md
  I01-files-folders-storage/README.md
  F01-step-by-step-thinking/README.md
  E01-first-web-page/README.md
  WEB01-html-semantics/README.md
~~~

These nested folders are historical examples only. The current repository stores canonical lessons as flat files such as [Z01](tutorials/Z01.md), [I01](tutorials/I01.md), [F01](tutorials/F01.md), [E01](tutorials/E01.md) and [WEB01](tutorials/WEB01.md) directly under `tutorials/`. Keep supporting assets separately unless a migration is intentionally designed.

### Module status lifecycle

- **planned:** listed on this graph, no finished lesson.
- **drafting:** lesson and assets actively being authored.
- **review:** checked for clarity, correctness, access and safety with a beginner tester.
- **published:** actual lesson exists, links work, exercises and verification were tested.
- **needs-update:** published content no longer reflects a tool, version or best practice.

**Do not change the whole graph to "published" when only one lesson is complete.**

Each new lesson PR should: (1) include its ID and prerequisite links; (2) run its exercise; (3) get one novice clarity review; (4) mark the module status in the registry; and (5) review the incoming and outgoing dependency edges.

### Release order for developing the actual content

| Wave | Publish | Why first? |
| --- | --- | --- |
| **0** | Z01–Z06 + ZG | Remove the "I can't use a computer" barrier |
| **1** | I01–I11 + IG | Give immediate digital independence |
| **2** | F01–F12 + FG | Build transferable understanding and confidence |
| **3** | E01–E13 + EG | Let learners experience fields before deciding |
| **4** | One full specialization, with its capstone | Prove end-to-end learning and improve the template |
| **5** | Remaining specializations and bridges | Expand breadth without sacrificing lesson quality |
| **6** | Advanced electives, local-language adaptations and partner projects | Grow based on demand, evidence and resources |

**Original first-writing priority (now authored):** Z01–Z06 and ZG. Keep that beginner-first order for learners; the current authoring priority is quality assurance, stale-reference cleanup, and actual tool/novice validation.

### Coverage and tracking

Track progress by **authored, technically reviewed, novice-reviewed and validated lessons as separate states**. Do not count a file as demonstrated skill.

### Current manuscript coverage dashboard · 22 October 2026

| Scope | Authored files in current tree | What is not implied |
| --- | --- | --- |
| Shared foundation L0–L3 | 46 modules/gates | Device proficiency or novice review |
| Data-flow diagrams | DFD01–DFD05 (5 files) | Diagram rendering in every Markdown viewer |
| Specialty core/capstones | 37 tracks represented within the 561-file inventory | Per-track technical or classroom certification |
| Named tool-practice IDs | 206 unique graph IDs; matching tutorial files exist | Live account access, current vendor UI or successful tool execution |
| Explicit fine-grained sublessons | 20 files across ICT-T10, AIA-T01 and GEO-T03 sequences/gates | Six separate files for every other tool |
| Total standalone tutorial files | 561 | File count is not a quality score or course completion |

**Inventory source:** [Manifest generator](scripts/build_curriculum_manifest.py) · [21 October tree snapshot](curriculum/manifest_snapshot_2026-10-21.json) · [QA register](docs/QA_TASKS_2026-10-21.md). The dated snapshot is historical; run the generator at the current checkout for an updated inventory.

## 11. Expanded curriculum: all previously deferred fields are now in the graph

**Historical design note (v0.2):** The track list below originally described planned coverage. Since then, standalone Markdown lessons have been added for the named conceptual modules, capstones and tool labs in the current tree. Follow the actual links and check each file's evidence status; written content does not certify tool execution or learner competence. A student can still start at Z01, traverse shared foundations, and enter each track through its bridge.

| Track | Field | Entry bridge after FG + EG | Capstone |
| --- | --- | --- | --- |
| **ACC** | Digital accessibility and assistive technology | F08 → UX04 (or accessibility orientation ACC01) | Audit and improve a learning resource for keyboard, screen-reader and visual accessibility |
| **DBE** | Database administration and data engineering | DAN05 + SDE03 | Ingest, validate, store and recover a small dataset |
| **RES** | Research methods and academic computing | DAN01 + F12 | Reproducible mini-study with references and research-ethics notes |
| **TWR** | Technical writing, documentation and instruction | I06 + F12 | Beginner-proof illustrated help guide and tested exercise |
| **QAE** | Software quality assurance and testing | SDE02; add WEB04 for browser testing | Reproducible test suite, issue reports and regression checklist |
| **GMD** | 2D/3D graphics, animation and game development | GRA03 + SDE02 for interactive games | Playable small educational game or animated scene |
| **BLC** | Blockchain and distributed systems | SDE05 + NET01 | Documented simulation or local test-network prototype |
| **FIN** | Financial technology and digital payments | BUS04 + SDE05 + SEC01 | Secure payment-flow prototype using sandbox credentials |
| **AGR** | Agricultural technology and digital extension | F09 + (DAN02 or GEO03) | Farmer-facing advice or record-keeping prototype with expert review |
| **HLT** | Health informatics and healthcare systems | DAN01 + F09 + SEC01 | Synthetic-patient workflow that protects sensitive information |
| **GOV** | Public-sector digital services and civic technology | OPS03 + F09 | Accessible government-service prototype with privacy safeguards |
| **MAT** | Mathematics for data, simulation and machine learning | F03 + F04 | Illustrated notebook explaining a real calculation and uncertainty |
| **AIR** | AI research, model development and MLOps | MLE05 + AIA05 + MAT04 | Reproducible, evaluated model experiment with a model card |
| **DEV** | DevOps, DevSecOps and reliability engineering | NET04 + SEC03 + SDE04 | Automated, monitored release with documented rollback |
| **CAR** | Freelancing, professional communication and career readiness | F12 + BUS01 | Verified portfolio, proposal and practice client presentation |
| **EDU** | Education technology and instructional design | F12 + UX01 | Tested accessible micro-course with learner feedback |

### ACC: Inclusive design, accessibility and assistive tools
- **ACC01:** Understand diverse access needs and disability-inclusive design without stereotypes.
- **ACC02:** Readability, captions, alt text, contrast and content structure.
- **ACC03:** Keyboard navigation, focus order, accessible forms and error messages.
- **ACC04:** Screen readers, magnification, speech input and assistive-device demonstrations.
- **ACC05:** Run manual checks, interpret automated reports and observe real-user feedback.
- **ACC-C:** Repair a deliberately inaccessible page or document; publish before/after evidence.
- **Sequence:** F08 → ACC01 → ACC02 → ACC03 → ACC04 → ACC05 → ACC-C. UX04 supports deeper work but is not a barrier to entry.

**Authored ACC sequence:** [ACC01](tutorials/ACC01.md) → [ACC02](tutorials/ACC02.md) → [ACC03](tutorials/ACC03.md) → [ACC04](tutorials/ACC04.md) → [ACC05](tutorials/ACC05.md) → [ACC-C](tutorials/ACC-C.md). The full written ACC specialization is authored; live disabled-user validation remains outstanding.

### DBE: Databases, administration and data engineering
- **DBE01:** Entities, tables, primary keys, relationships and normalization.
- **DBE02:** SQL create/read/update/delete and joins on invented practice data.
- **DBE03:** Import, clean, transform and validate datasets.
- **DBE04:** Database permissions, indexes, backups and migrations.
- **DBE05:** Introductory ETL/ELT, pipelines, scheduling, observability and failure recovery.
- **DBE-C:** Move a small public or synthetic dataset through a validated, restartable pipeline.
- **Sequence:** DAN05 + SDE03 → DBE01 → DBE02 → DBE03 → DBE04 → DBE05 → DBE-C.

**Authored DBE sequence:** [DBE01](tutorials/DBE01.md) → [DBE02](tutorials/DBE02.md) → [DBE03](tutorials/DBE03.md) → [DBE04](tutorials/DBE04.md) → [DBE05](tutorials/DBE05.md) → [DBE-C](tutorials/DBE-C.md). The full written DBE specialization is authored; live learner/system validation remains outstanding.

### RES: Research methods and academic computing

**Authored Markdown lessons:** [RES02](tutorials/RES02.md) → [RES03](tutorials/RES03.md) → [RES04](tutorials/RES04.md) → [RES05](tutorials/RES05.md) → [RES-C](tutorials/RES-C.md) → [RES-T01](tutorials/RES-T01.md) → [RES-T02](tutorials/RES-T02.md). Each is a written teaching resource pending real learner and named-tool validation; graph nodes below show the intended scope.

- **RES01:** Research questions, hypotheses, variables and study design.
- **RES02:** Finding, judging, citing and organizing credible literature.
- **RES03:** Data collection, consent, sampling, ethics and reproducible notebooks.
- **RES04:** Descriptive analysis, uncertainty, interpretation and limitations.
- **RES05:** Reports, figures, citations, presentation and avoiding plagiarism.
- **RES-C:** Write and present an ethical, reproducible mini-study.
- **Sequence:** DAN01 + F12 → RES01 → RES02 → RES03 → RES04 → RES05 → RES-C.


**Authored pathway:** [RES01](tutorials/RES01.md) → [RES02](tutorials/RES02.md) → [RES03](tutorials/RES03.md) → [RES04](tutorials/RES04.md) → [RES05](tutorials/RES05.md) → [RES-C](tutorials/RES-C.md). Tool labs: [RES-T01](tutorials/RES-T01.md) and [RES-T02](tutorials/RES-T02.md). Fictional study results are not empirical findings.

### TWR: Technical writing, documentation and teaching
- **TWR01:** Explain unfamiliar terms, audiences and task outcomes.
- **TWR02:** Write step-by-step procedures, commands and expected screenshots.
- **TWR03:** Markdown, diagrams, documentation navigation and revision.
- **TWR04:** Usability-test instructions with a genuine novice.
- **TWR05:** Version documentation, accessibility, licenses and maintenance.
- **TWR-C:** Publish and revise one beginner-tested tutorial with an exercise.
- **Sequence:** F12 → TWR01 → TWR02 → TWR03 → TWR04 → TWR05 → TWR-C.

### QAE: Quality assurance and software testing
- **QAE01:** User expectations, acceptance criteria and test cases.
- **QAE02:** Manual functional, accessibility and exploratory testing.
- **QAE03:** Debugging, defect reports, severity, reproduction and retesting.
- **QAE04:** Automated unit and integration tests; mock external dependencies.
- **QAE05:** Browser regression, CI checks, test data and coverage limits.
- **QAE-C:** Test a small app and deliver runnable tests plus a transparent QA report.
- **Sequence:** SDE02 → QAE01 → QAE02 → QAE03 → QAE04 → QAE05 → QAE-C.


**Authored pathway:** [QAE01](tutorials/QAE01.md) → [QAE02](tutorials/QAE02.md) → [QAE03](tutorials/QAE03.md) → [QAE04](tutorials/QAE04.md) → [QAE05](tutorials/QAE05.md) → [QAE-C](tutorials/QAE-C.md).

**Tool labs:** [QAE-T01](tutorials/QAE-T01.md) · [QAE-T02](tutorials/QAE-T02.md) · [QAE-T03](tutorials/QAE-T03.md) · [QAE-T04](tutorials/QAE-T04.md). The two toy pytest snippets were locally executed once using pytest 9.0.2 (7 passing checks combined); not a production or classroom QA pass. [SDE02](tutorials/SDE02.md) is now authored and linked in the prerequisite chain; its file does not itself prove learner mastery.

### GMD: Digital illustration, 2D/3D design, animation and games
- **GMD01:** Assets, frames, timeline, layers, vector versus raster.
- **GMD02:** Illustration, sprites, character sheets and basic animation.
- **GMD03:** 3D meshes, scenes, transforms, camera and lighting.
- **GMD04:** Game objects, interactions, scoring, feedback and sound.
- **GMD05:** Playtesting, performance, accessibility and export.
- **GMD-C:** Deliver a small interactive game or an animated educational asset.
- **Sequence:** GRA03 → GMD01 → GMD02 → GMD03 (optional for 2D games); SDE02 + GMD02 → GMD04 → GMD05 → GMD-C.


**Authored new pathway:** [GMD01](tutorials/GMD01.md) → [GMD02](tutorials/GMD02.md) → [GMD03](tutorials/GMD03.md) → [GMD04](tutorials/GMD04.md) → [GMD05](tutorials/GMD05.md) → [GMD-C](tutorials/GMD-C.md).

**Tool practice authored:** [GMD-T01: Pencil2D Animation Lab](tutorials/GMD-T01.md) · [GMD-T02: Blender Badge Lab](tutorials/GMD-T02.md) · [GMD-T03: Godot Button Quiz Lab](tutorials/GMD-T03.md) · [GMD-T04: Scratch Three-Round Game](tutorials/GMD-T04.md) · [GMD-T05: Unity 2D Scene Lab](tutorials/GMD-T05.md). **Bridge:** [GRA03](tutorials/GRA03.md) and [SDE02](tutorials/SDE02.md) now have standalone files. Classroom execution, export checks and learner mastery remain pending.

### BLC: Blockchain and distributed systems
- **BLC01:** Ledgers, replication, consensus and trust assumptions.
- **BLC02:** Hashing, signatures, wallets and key custody concepts.
- **BLC03:** Smart contract logic and sandbox/test-network execution.
- **BLC04:** Gas, transaction lifecycle, failure cases and security.
- **BLC05:** Compare blockchain against an ordinary database; document when **not** to use it.
- **BLC-C:** Build a small, audited-for-learning local/testnet demonstration with no real funds.
- **Sequence:** SDE05 + NET01 → BLC01 → BLC02 → BLC03 → BLC04 → BLC05 → BLC-C.

**Authored BLC sequence:** [BLC01](tutorials/BLC01.md) → [BLC02](tutorials/BLC02.md) → [BLC03](tutorials/BLC03.md) → [BLC04](tutorials/BLC04.md) → [BLC05](tutorials/BLC05.md) → [BLC-C](tutorials/BLC-C.md). The full written BLC specialization is authored; only local/test-network practice with no real funds is permitted and live validation remains outstanding.

### FIN: Financial technology and digital payments
- **FIN01:** Payments, wallets, bank transfers, balances and ledgers.
- **FIN02:** Payment initiation, asynchronous confirmations and webhooks.
- **FIN03:** Idempotency, reconciliation, retries and dispute handling.
- **FIN04:** Authentication, fraud prevention, data minimization and applicable compliance overview.
- **FIN05:** Sandbox integration, failure testing and customer support flows.
- **FIN-C:** Document and test a sandbox checkout with verified webhook handling and reconciliation.
- **Sequence:** BUS04 + SDE05 + SEC01 → FIN01 → FIN02 → FIN03 → FIN04 → FIN05 → FIN-C. Never use actual customers' money in tutorials.


**Authored FIN sequence:** [FIN01](tutorials/FIN01.md) → [FIN02](tutorials/FIN02.md) → [FIN03](tutorials/FIN03.md) → [FIN04](tutorials/FIN04.md) → [FIN05](tutorials/FIN05.md) → [FIN-C](tutorials/FIN-C.md). Financial correctness requires actual secure, authorized system testing in addition to reading these lessons.

**Authored FIN tool labs:** [FIN-T01](tutorials/FIN-T01.md) (provider test mode), [FIN-T02](tutorials/FIN-T02.md) (SQLite journal), [FIN-T03](tutorials/FIN-T03.md) (local mock API), [FIN-T04](tutorials/FIN-T04.md) (Calc reconciliation). No real funds or live API secrets allowed in the teaching repo.

**Roadmap dependency note:** SDE05 and SEC01 are not yet written lessons; learners can study existing BUS04, DBE01, I04 and F06 but must not be marked as having completed those absent specialist security prerequisites. Classroom, provider execution and independent audit validation remain pending.

### AGR: Agricultural technology and extension services
- **AGR01:** Farmer needs, crop calendars, livestock and responsible advice boundaries.
- **AGR02:** Digital farm records, local-language labels and offline data collection.
- **AGR03:** GIS, weather and satellite-data awareness; uncertainty and local validation.
- **AGR04:** Image collection, labelling, model limitations and extension-officer verification.
- **AGR05:** Offline-first mobile delivery, accessibility and farmer feedback.
- **AGR-C:** Prototype a consent-aware farm record or advisory workflow with clearly identified expert review.
- **Sequence:** F09 + DAN02 → AGR01 → AGR02 → AGR03 → AGR04 → AGR05 → AGR-C; GEO03 recommended before advanced AGR03.

**Authored AGR sequence:** [AGR01](tutorials/AGR01.md) → [AGR02](tutorials/AGR02.md) → [AGR03](tutorials/AGR03.md) → [AGR04](tutorials/AGR04.md) → [AGR05](tutorials/AGR05.md) → [AGR-C](tutorials/AGR-C.md). The full written AGR specialization is authored; farmer, field and extension-officer validation remain outstanding.

### HLT: Health informatics and digital health
- **HLT01:** Patient journey, records, appointments and clinical versus administrative roles.
- **HLT02:** Structured health data, coding concepts and interoperability fundamentals.
- **HLT03:** Consent, access control, audit logs and retention.
- **HLT04:** Patient-safety validation, human oversight and downtime workflows.
- **HLT05:** Design and usability testing using only synthetic or properly authorized examples.
- **HLT-C:** Demonstrate a synthetic medical-record workflow with role-based access and audit events.
- **Sequence:** DAN01 + F09 + SEC01 → HLT01 → HLT02 → HLT03 → HLT04 → HLT05 → HLT-C. No unreviewed AI diagnosis or real patient data.

### GOV: Public-sector digital services
- **GOV01:** Citizens, accessibility, public-service journeys and service maps.
- **GOV02:** Forms, identity concepts, eligibility and inclusion.
- **GOV03:** Workflow transparency, records, procurement and accountability basics.
- **GOV04:** Privacy impact, security, grievance routes and public feedback.
- **GOV05:** Service metrics, responsible open data and pilot evaluation.
- **GOV-C:** Test an accessible citizen-service mock-up, including a low-tech alternative.
- **Sequence:** OPS03 + F09 → GOV01 → GOV02 → GOV03 → GOV04 → GOV05 → GOV-C.


**Authored new pathway:** [GOV01](tutorials/GOV01.md) → [GOV02](tutorials/GOV02.md) → [GOV03](tutorials/GOV03.md) → [GOV04](tutorials/GOV04.md) → [GOV05](tutorials/GOV05.md) → [GOV-C](tutorials/GOV-C.md).

**Tool practice authored:** [GOV-T01: Penpot Service Prototype](tutorials/GOV-T01.md) · [GOV-T02: Google Forms Practice Intake](tutorials/GOV-T02.md). **Bridge:** [OPS03](tutorials/OPS03.md) now has a standalone file. Mock services are not official government systems, and written prerequisites do not establish learner mastery.

### MAT: Applied mathematics for advanced technology
- **MAT01:** Algebra refresher, functions, graphs, notation and units.
- **MAT02:** Vectors, matrices and basic linear algebra visualizations.
- **MAT03:** Probability, conditional probability and distributions.
- **MAT04:** Rates of change, derivatives, gradients and optimization intuition.
- **MAT05:** Sampling, uncertainty, numerical computing and error.
- **MAT-C:** Explain and implement a numerical example with a hand calculation and notebook.
- **Sequence:** F03 + F04 → MAT01 → MAT02 → MAT03 → MAT04 → MAT05 → MAT-C. More advanced calculus is an elective after MAT04.

### AIR: AI research, training and MLOps
- **AIR01:** Read papers, define baselines and formulate measurable hypotheses.
- **AIR02:** Curate lawful datasets, de-duplicate, split and document provenance.
- **AIR03:** Frameworks, tensors, training loops and fine-tuning fundamentals.
- **AIR04:** Evaluation, ablations, robustness, fairness and reproducibility.
- **AIR05:** Experiment tracking, registries, deployment monitoring, rollback and resource budgeting.
- **AIR-C:** Reproduce a modest model comparison, publish evaluation and a model card.
- **Sequence:** MLE05 + AIA05 + MAT04 → AIR01 → AIR02 → AIR03 → AIR04 → AIR05 → AIR-C. CPU-friendly alternatives first.

**Authored AIR sequence:** [AIR01](tutorials/AIR01.md) → [AIR02](tutorials/AIR02.md) → [AIR03](tutorials/AIR03.md) → [AIR04](tutorials/AIR04.md) → [AIR05](tutorials/AIR05.md) → [AIR-C](tutorials/AIR-C.md). The full written AIR specialization is authored; live replication/deployment validation remains outstanding.

### DEV: DevOps, DevSecOps and service reliability
- **[DEV01](tutorials/DEV01.md):** Environments, source control, release lifecycle and secrets.
- **[DEV02](tutorials/DEV02.md):** CI checks, dependency safety and artifact verification.
- **[DEV03](tutorials/DEV03.md):** Containers, infrastructure configuration and safe deployment.
- **[DEV04](tutorials/DEV04.md):** Logs, monitoring, error budgets, backups and incident response.
- **[DEV05](tutorials/DEV05.md):** Rollbacks, disaster recovery drills and change control.
- **[DEV-C](tutorials/DEV-C.md):** Deploy, monitor, break safely in a lab, and recover a small service.
- **Sequence:** NET04 + SEC03 + SDE04 → DEV01 → DEV02 → DEV03 → DEV04 → DEV05 → DEV-C.

**Authored DEV sequence:** All five linked lessons and the capstone specification are written. Lab execution, software-version review and novice evaluation remain outstanding; roadmap-only NET04/SEC03/SDE04 prerequisites still require instruction or demonstrated equivalence.

### CAR: Careers, freelancing and professional effectiveness
- **CAR01:** Interests, transferable skills, work ethics and realistic pathways.
- **CAR02:** Portfolios, CVs, cover letters and job-search verification.
- **CAR03:** Client discovery, scoping, estimates and professional proposals.
- **CAR04:** Contracts basics, records, invoicing, negotiation and safer payments.
- **CAR05:** Interviews, presentations, communication and continuing learning.
- **CAR-C:** Present a verifiable portfolio and complete a mock client brief.
- **Sequence:** F12 + BUS01 → CAR01 → CAR02 → CAR03 → CAR04 → CAR05 → CAR-C.

**Authored CAR sequence:** [CAR01](tutorials/CAR01.md) → [CAR02](tutorials/CAR02.md) → [CAR03](tutorials/CAR03.md) → [CAR04](tutorials/CAR04.md) → [CAR05](tutorials/CAR05.md) → [CAR-C](tutorials/CAR-C.md). The full written CAR specialization is authored; live recruiter/client validation remains outstanding.

### EDU: Education technology and instructional design
- **EDU01:** Learner needs, learning objectives and prerequisite mapping.
- **EDU02:** Lesson sequencing, demonstrations, practice and cognitive load.
- **EDU03:** Quizzes, demonstrations of mastery and useful feedback.
- **EDU04:** Learning platforms, accessibility, offline delivery and analytics ethics.
- **EDU05:** Pilot with beginners, document confusion and revise.
- **EDU-C:** Publish a tested short course containing lessons, exercises and measurable outcomes.
- **Sequence:** F12 + UX01 → EDU01 → EDU02 → EDU03 → EDU04 → EDU05 → EDU-C.

**Authored EDU sequence:** [EDU01](tutorials/EDU01.md) → [EDU02](tutorials/EDU02.md) → [EDU03](tutorials/EDU03.md) → [EDU04](tutorials/EDU04.md) → [EDU05](tutorials/EDU05.md) → [EDU-C](tutorials/EDU-C.md).

**Authored tool labs:** [EDU-T01](tutorials/EDU-T01.md) (Google Classroom), [EDU-T02](tutorials/EDU-T02.md) (Moodle), [EDU-T03](tutorials/EDU-T03.md) (H5P), [EDU-T04](tutorials/EDU-T04.md) (OBS Studio). **Dependency caveat:** UX01 is not authored; use existing F08 and ACC02 as a temporary bridge. Authored files do not establish novice usability or successful external-tool tests.

### Expanded pathway graph

~~~mermaid
flowchart TB
    CORE["L2 foundation + L3 exploration"] --> EXIST["Original 18 specializations"]
    CORE --> ADD["16 additional specializations"]
    EXIST --> WEB["WEB / SDE / NET / SEC"]
    EXIST --> DATA["DAN / DSC / MLE / AIA"]
    EXIST --> CREATIVE["GRA / UX / MED"]
    EXIST --> PUBLIC["BUS / OPS / GEO"]
    WEB --> DBE["DBE / QAE / DEV / FIN / BLC"]
    DATA --> MAT["MAT / AIR / RES"]
    CREATIVE --> ACC["ACC / TWR / GMD / EDU"]
    PUBLIC --> AGR["AGR / HLT / GOV / CAR"]
    DBE --> CAP["Specialty capstone"]
    MAT --> CAP
    ACC --> CAP
    AGR --> CAP
~~~

This is a **high-level map**; use the precise prerequisites in the tables and numbered lesson chains, especially when a specialty has a multi-track bridge.

## 12. Software-by-software practice laboratory

**Critical change:** General knowledge alone is not a usable digital skill. The current tree contains standalone written tool tutorials for the graph's 206 named software-practice IDs. File existence does not mean subscriptions are available, the named software has been executed, or a learner has passed an independent task.

### 12.1 Universal tool tutorial format

Every tool is taught as a **standalone sequence**, not as a rapid-fire comparison of ten apps:

| Step | Example learner milestone | Required evidence |
| --- | --- | --- |
| **T.1: Meet the tool** | Identify purpose, parts of interface and when *not* to use it | Explain its role in plain language |
| **T.2: Access and safety** | Open/install or use a safe web version, check costs, permissions and privacy | Launch successfully or use a supplied guided demo |
| **T.3: First guided task** | Follow screenshots or video to complete one tiny task | Save the first output |
| **T.4: Repeat and customize** | Do the same task on different data without step-by-step prompting | Produce a different example |
| **T.5: Real mini-project** | Complete a useful small outcome | Submit artifact and short explanation |
| **T.6: Recover and share** | Fix a common error, export correctly, close account/file safely | Demonstrate recovery and safe sharing |

**Editorial rule:** One software tool **at a time** per tutorial. When a field requires several tools, begin with a fully guided tool, complete its practical gate, and only then move to the next. Do not make unrelated software setup a surprise hidden prerequisite.

**Software choice and limitations:** Examples are candidates, not paid endorsements. Confirm current versions, availability, platform requirements, quotas, age restrictions, regional access, and data handling when writing each lesson. Prefer a free or offline alternative; never require a credit card as a gate. Use simulated accounts, non-sensitive data and screenshots when a product is unavailable. Each tool lesson must link back to the **conceptual lesson** it illustrates.

### 12.2 Absolute-beginner software route (L0 and L1)

The learner should encounter these in this order, using what they already have. An **or** means equivalent accessible alternatives, **not** two mandatory courses.

| Tool ID | Software / environment | Specific practice outcome | Prerequisite |
| --- | --- | --- | --- |
| **ICT-T01** | Android Home, Settings and quick controls | Adjust brightness, volume, language and screen lock | Z03 |
| **ICT-T02** | Android Files / Files by Google | Create folder, rename, move and recover a practice file | Z05 |
| **ICT-T03** | Windows desktop and File Explorer | Use Start, taskbar, copy/paste and organize files | Z04 |
| **ICT-T04** | Android keyboard / Windows Notepad | Type, correct, select, save and reopen a note | Z04 |
| **ICT-T05** | Chrome / Firefox / Edge | Open a tab, search, bookmark, download safely | I02 |
| **ICT-T06** | Gmail / another available email client | Create account safely, compose, attach, reply and find a message | I04 |
| **ICT-T07** | Google Drive / OneDrive / local folders | Upload, create folder, manage sharing and download | I01 + I05 |
| **ICT-T08** | Google Docs | Format a one-page letter and export as PDF | I06 |
| **ICT-T09** | LibreOffice Writer / Microsoft Word | Write, style, save, print and reopen a document | I06 |
| **ICT-T10** | Google Sheets | Make a simple budget, SUM, sort and chart | I07 |
| **ICT-T11** | LibreOffice Calc / Microsoft Excel | Make the same budget offline, formulas and printable view | I07 |
| **ICT-T12** | Google Slides | Create a 3-slide lesson with readable text and images | I08 |
| **ICT-T13** | LibreOffice Impress / PowerPoint | Present, reorder and export slides | I08 |
| **ICT-T14** | Google Forms / Microsoft Forms | Build a privacy-respecting sample survey and inspect answers | I09 |
| **ICT-T15** | PDF viewer / built-in print-to-PDF | Open, search, print and share a PDF safely | I08 |
| **ICT-T16** | Video conferencing tool (Meet / Teams / Zoom) | Join, mute, use chat, share content only with permission | I11 |
| **ICT-T17** | Calendar / reminders / task app | Create a schedule, reminder and completed task | I11 |
| **ICT-T18** | Password manager and multifactor authentication | Create a unique password and recover account safely | I04 |
| **ICT-T19** | Device backup / storage settings | Back up a harmless test file and restore it | I01 + I10 |
| **ICT-T20** | Camera, gallery and basic photo editor | Capture, crop, rename and remove location data where possible | Z05 + I10 |

**Device access option:** A phone-only learner can do ICT-T01, T02, T04–T08 and T10–T20 where supported. ICT-T03, T09, T11 and T13 require a desktop/laptop route or supervised demo. The gate checks outcomes, not a particular brand.

### 12.3 Web, programming, apps, networking and testing tool paths

| Tool ID | One tool at a time | Learner's practice project | Start after |
| --- | --- | --- | --- |
| **WEB-T01** | Visual Studio Code | Create, edit and save a folder containing a web page | WEB01 |
| **WEB-T02** | Browser developer tools | Inspect a heading, change CSS and find an error | WEB02 |
| **WEB-T03** | Git (local) | Commit two working versions and undo a deliberate mistake | SDE04 introduction |
| **WEB-T04** | GitHub | Create repository, README, branch and pull request | WEB-T03 |
| **WEB-T05** | Node.js and npm | Run a small JavaScript project and understand packages | WEB03 |
| **WEB-T06** | Vite | Scaffold and build a static web interface | WEB-T05 |
| **WEB-T07** | React | Make a reusable component and an interactive checklist | WEB04 |
| **WEB-T08** | Tailwind CSS | Style a responsive card with accessibility checks | WEB02 |
| **WEB-T09** | Flask | Build a simple local HTTP API | SDE02 |
| **WEB-T10** | PHP | Process a practice form with validation | WEB04 |
| **WEB-T11** | PostgreSQL or MySQL | Create a table and connect a small local application | DBE02 |
| **WEB-T12** | Postman / Insomnia / curl | Test a local API success and error response | WEB05 |
| **WEB-T13** | Vercel / another supported host | Publish a non-sensitive demo and inspect a failed build | WEB06 |
| **SDE-T01** | Python interpreter and IDLE / Thonny | Print text, take input and debug a calculator | SDE02 |
| **SDE-T02** | Terminal / command prompt | Navigate folders and run a safe script | SDE02 |
| **SDE-T03** | Python venv and pip | Create a project environment and install a pinned package | SDE03 |
| **SDE-T04** | pytest | Write and run a test that catches a defect | SDE04 |
| **SDE-T05** | GitHub Actions | Automatically run tests on a small pull request | SDE04 + SDE-T04 |
| **MOB-T01** | Browser PWA developer tools | Inspect manifest and test an offline page | MOB03 |
| **MOB-T02** | Capacitor | Wrap a safe demo PWA for Android | MOB04 |
| **MOB-T03** | Android Studio / emulator | Run an app in emulator and inspect logs | MOB03 |
| **NET-T01** | Windows network settings / Linux network tools | Inspect local IP, connection and DNS response | NET01 |
| **NET-T02** | Wireshark (own lab) | Identify DNS and HTTP traffic in an authorized capture | NET01 |
| **NET-T03** | Linux terminal | Navigate, check permissions and read a log | NET02 |
| **NET-T04** | Docker | Run a contained sample service and stop/remove it | NET03 |
| **NET-T05** | Uptime check / log viewer | Notice an error, record an incident and verify recovery | NET04 |
| **SEC-T01** | Browser security settings | Check safe browsing, permissions and a sample phishing page | SEC01 |
| **SEC-T02** | Password manager / MFA setup | Enforce strong unique credentials for practice accounts | SEC01 |
| **SEC-T03** | OWASP Juice Shop in local authorized lab | Document one supplied vulnerability and its mitigation | SEC04 |
| **SEC-T04** | OWASP ZAP on local authorized app | Inspect a practice application; document non-destructive findings | SEC04 |
| **QAE-T01** | Browser test case spreadsheet | Write, run and report ten understandable tests | QAE02 |
| **QAE-T02** | Playwright | Automate one user flow in a dedicated sample site | QAE04 |
| **QAE-T03** | pytest | Verify expected failures, edge cases and regression | QAE04 |
| **QAE-T04** | GitHub Issues / Projects | File reproducible defects and track fixes | QAE03 |

**Safety:** Network packets and security tools are demonstrated only against local, simulated or explicitly authorized environments. Do not use classroom exercises to scan public services or access other users' devices.

### 12.4 Data analysis, statistics, GIS and data engineering tools

| Tool ID | One software product | Learner's practice project | Start after |
| --- | --- | --- | --- |
| **DAN-T01** | Excel or LibreOffice Calc | Import messy sales data; clean and chart it | DAN02 |
| **DAN-T02** | Google Sheets | Formulas, filter, pivot-style summary and sharing | DAN02 |
| **DAN-T03** | Power BI Desktop (supported Windows PC) | Create a two-page dashboard with appropriate measures | DAN03 |
| **DAN-T04** | Looker Studio | Build and explain an online report from fake data | DAN03 |
| **DAN-T05** | SQLite and DB Browser for SQLite | Write and save simple SQL queries | DAN05 |
| **DAN-T06** | PostgreSQL / pgAdmin | JOIN two tables and export a result | DAN05 |
| **DSC-T01** | JupyterLab / Jupyter Notebook | Run, rerun and save an annotated notebook | DSC01 |
| **DSC-T02** | Python pandas | Read a CSV, fix missing values and group records | DSC02 |
| **DSC-T03** | Matplotlib | Create a labelled, honest chart with source description | DSC04 |
| **DSC-T04** | NumPy | Explain arrays through everyday numeric examples | DSC02 + MAT01 |
| **DSC-T05** | SciPy / statsmodels | Fit and interpret a small statistical model cautiously | DSC03 |
| **MLE-T01** | scikit-learn | Baseline classifier with separate train/test data | MLE02 |
| **MLE-T02** | Orange Data Mining | Build a visual model pipeline without coding | MLE01 |
| **MLE-T03** | KNIME Analytics Platform | Clean, join and score example data using nodes | MLE03 |
| **DBE-T01** | DB Browser for SQLite | Create and query a relational practice database | DBE02 |
| **DBE-T02** | PostgreSQL / pgAdmin | Create roles and perform backup-and-restore drill | DBE04 |
| **DBE-T03** | Python pandas + SQL | Import, transform, validate and insert rows | DBE03 |
| **DBE-T04** | Apache Airflow (resource permitting) | Schedule and troubleshoot a toy data pipeline | DBE05 |
| **GEO-T01** | Google Maps / OpenStreetMap | Read symbols, place points and verify location accuracy | GEO01 |
| **GEO-T02** | Google Earth Pro | Explore a place, add placemarks and export a map | GEO02 |
| **GEO-T03** | QGIS | Load, style and export a boundary map | GEO03 |
| **GEO-T04** | QGIS processing tools | Buffer locations, clip a layer and calculate area | GEO04 |
| **GEO-T05** | Copernicus Browser | Explore Sentinel imagery, dates, clouds and true-colour views | GEO05 |
| **GEO-T06** | QGIS raster calculator | Calculate a sample NDVI map with valid imagery bands | GEO05 |
| **GEO-T07** | Google Earth Engine (eligible access required) | Analyse a small permitted area and document cloud masking | GEO05 |
| **GEO-T08** | PostgreSQL + PostGIS | Store geometries and perform an introductory spatial query | GEO04 + DBE02 |

**Data integrity:** Never present tiny exercise datasets as evidence for a population. Teach source documentation, missing data, uncertainty, projection units and reproducible calculations.

### 12.5 Graphic design, UX, multimedia, 3D and accessibility tools

| Tool ID | One software product | Learner's practice project | Start after |
| --- | --- | --- | --- |
| **GRA-T01** | Canva | Design a readable community notice and export PDF | GRA01 |
| **GRA-T02** | GIMP | Crop, retouch and export a web-ready photo | GRA03 |
| **GRA-T03** | Inkscape | Draw a vector icon and export SVG | GRA03 |
| **GRA-T04** | Krita | Draw simple artwork using layers | GRA03 |
| **GRA-T05** | Adobe Photoshop (optional paid path) | Correct and export a sample photo | GRA04 |
| **GRA-T06** | Adobe Illustrator (optional paid path) | Make a scalable logo | GRA04 |
| **UX-T01** | Figma | Create frames, components and clickable prototype | UX03 |
| **UX-T02** | Penpot | Build the same basic prototype with a different tool | UX03 |
| **UX-T03** | FigJam / diagrams.net | Map a customer journey and task flow | UX02 |
| **UX-T04** | Browser accessibility inspector | Inspect hierarchy, contrast and keyboard navigation | UX04 |
| **MED-T01** | Phone camera app | Record a 30-second, consent-aware demonstration | MED02 |
| **MED-T02** | Audacity | Clean and normalize speech in a sample recording | MED03 |
| **MED-T03** | Kdenlive / Shotcut | Cut and caption a one-minute tutorial | MED03 |
| **MED-T04** | OBS Studio | Record a screen tutorial with mic levels checked | MED03 |
| **MED-T05** | DaVinci Resolve (suitable PC required) | Edit footage with titles and export settings | MED03 |
| **GMD-T01** | Pencil2D | Draw and animate a simple bouncing object | GMD02 |
| **GMD-T02** | Blender | Model, light and render a simple 3D room | GMD03 |
| **GMD-T03** | Godot Engine | Build a simple 2D scene with keyboard or touch controls | GMD04 |
| **GMD-T04** | Scratch | Build a beginner-friendly sprite game | F07 |
| **GMD-T05** | Unity (optional resource-heavy path) | Explore scenes and input in a small sample game | GMD04 |
| **ACC-T01** | NVDA on Windows (supported setup) | Navigate a sample document with a screen reader | ACC04 |
| **ACC-T02** | Android TalkBack | Navigate simple phone content with spoken feedback | ACC04 |
| **ACC-T03** | axe DevTools / browser accessibility checks | Find and fix labelled-form errors | ACC05 |
| **ACC-T04** | Keyboard-only browser workflow | Complete a form without touching a mouse | ACC03 |

**Design choice:** Learners do not need Adobe subscriptions or high-end graphics hardware to meet basic design mastery. Include resource-light alternatives and state export formats and copyright restrictions.

### 12.6 Business, administration, career and education software

| Tool ID | One software product | Learner's practice project | Start after |
| --- | --- | --- | --- |
| **BUS-T01** | Google Forms / Microsoft Forms | Prepare and analyze an ethical customer-discovery survey | BUS01 |
| **BUS-T02** | Google Sheets / LibreOffice Calc | Record costs, revenue, margins and cash movements | BUS04 |
| **BUS-T03** | diagrams.net / Business Model Canvas template | Make a one-page business model | BUS03 |
| **BUS-T04** | Wave / another available accounting tool | Demonstrate invoice and expense tracking with fake records | BUS04 |
| **MKT-T01** | Canva | Make a branded campaign poster | MKT02 |
| **MKT-T02** | Meta Business Suite (where available) | Plan and schedule an example social campaign | MKT03 |
| **MKT-T03** | Google Search Console (owned demo site) | Read an example search performance report | MKT03 |
| **MKT-T04** | Google Analytics (consent-aware demo) | Interpret a basic website engagement report | MKT04 |
| **PM-T01** | Trello | Convert a goal into tasks, owners and deadlines | PM03 |
| **PM-T02** | GitHub Projects | Link sample development issues to a simple board | PM03 |
| **PM-T03** | Notion / plain shared documents | Write scope, risk register and meeting log | PM02 |
| **OPS-T01** | Gmail / Outlook | Templates, attachment discipline and professional follow-ups | OPS01 |
| **OPS-T02** | Google Workspace / LibreOffice | Prepare an organized set of meeting files and reports | OPS03 |
| **OPS-T03** | Google Calendar | Arrange meetings and prevent scheduling confusion | OPS04 |
| **CAR-T01** | LinkedIn (or offline portfolio) | Write an accurate profile without invented credentials | CAR02 |
| **CAR-T02** | GitHub Pages / static website | Publish an evidence-based skills portfolio | CAR02 |
| **CAR-T03** | Document editor / PDF export | Prepare tailored CV and client proposal | CAR03 |
| **EDU-T01** | Google Classroom / another accessible LMS | Publish a mini-lesson, question and feedback | EDU04 |
| **EDU-T02** | Moodle (demo/local environment) | Create lessons, quiz and gradebook with fake learners | EDU04 |
| **EDU-T03** | H5P (where available) | Create one interactive learning checkpoint | EDU03 |
| **TWR-T01** | Markdown editor / VS Code | Write a clear tutorial with images and headings | TWR03 |
| **TWR-T02** | diagrams.net | Draw a simple process guide and export it | TWR03 |
| **TWR-T03** | GitHub | Track a tutorial correction through review | TWR05 |
| **RES-T01** | Zotero | Organize literature and insert formatted references | RES02 |
| **RES-T02** | JupyterLab / spreadsheet | Save a reproducible analysis and methods notes | RES03 |

### 12.7 Practical AI tools: one tool, one lesson, one achievement

**AIA must not become a random catalogue of AI websites.** Learners start with safe usage, compare evidence, then move to coding and local workflows only after the prerequisite bridge. Each row is an **individual tutorial node** with an output the learner can demonstrate. **Do not treat tools as equally capable, free, private or appropriate for children.** Check policies and regional/account requirements while authoring.

#### AIA route A: AI user literacy (non-coding)

| Sequential node | Tool | Do this alone before moving to the next |
| --- | --- | --- |
| **AIA-T01** | ChatGPT | Ask for a study explanation, request a worked example and verify two factual claims |
| **AIA-T02** | Google Gemini | Create and refine a structured study plan; inspect errors and limits |
| **AIA-T03** | Microsoft Copilot | Draft a professional memo and verify every factual statement |
| **AIA-T04** | Claude | Summarize a short permission-cleared document and check omissions |
| **AIA-T05** | Perplexity | Research a narrow question, open primary references and reject weak citations |
| **AIA-T06** | NotebookLM | Ask grounded questions of documents the learner has permission to upload |
| **AIA-T07** | Canva AI features (where available) | Design a poster, then correct errors, licensing and accessibility by hand |
| **AIA-T08** | Teachable Machine | Train a tiny supervised image or sound demo; explain bias and poor generalization |
| **AIA-T09** | Hugging Face Spaces | Run a publicly available demo, read its model card and record limitations |
| **AIA-T10** | Google AI Studio (eligible access) | Experiment with structured prompts, testing and data safety on synthetic examples |

**AIA route A prerequisites:** E05 + F10 → AIA01 → AIA02 → AIA03 → AIA-T01 → AIA-T02 → … → AIA-T10. Each tool is one-at-a-time, but a student without eligible access can substitute a documented, equivalent task and still pass the *skill* gate. Completion after AIA-T06 is a useful first AI-literacy milestone; remaining tools are electives, not a forced cost or account barrier.

#### AIA route B: local models, automation and coding integration

| Sequential node | Tool | Practical task | Required bridge |
| --- | --- | --- | --- |
| **AIA-T11** | Python + API client | Request a structured response, handle errors and safely store secrets | SDE02 + AIA03 |
| **AIA-T12** | Ollama (capable local computer) | Run a small local model and record hardware/response limits | AIA-T11; optional hardware |
| **AIA-T13** | LM Studio (capable computer) | Load a compatible model and compare outputs against a test list | AIA-T12 or conceptual demo |
| **AIA-T14** | Open WebUI (supported local environment) | Set up a local chat interface and review configuration/privacy | AIA-T12 |
| **AIA-T15** | n8n | Make a simple synthetic-data automation with a human approval step | AIA-T11 |
| **AIA-T16** | Flowise | Assemble a visual retrieval chain against a tiny authorized dataset | AIA-T11 |
| **AIA-T17** | LangChain | Code a small tool-using workflow with strict inputs and logging | AIA-T11 |
| **AIA-T18** | LangGraph | Add explicit states, checkpoints and human review to the workflow | AIA-T17 |
| **AIA-T19** | Chroma / Qdrant | Index a few permission-cleared texts and perform search | AIA04 |
| **AIA-T20** | Ragas / custom evaluation script | Measure retrieval accuracy on a small, labelled evaluation set | AIA-T19 + AIA05 |
| **AIA-T21** | Gradio | Wrap a model workflow in a small local interface | AIA-T11 |
| **AIA-T22** | Streamlit | Publish or run a safe local model evaluation dashboard | AIA-T20 |
| **AIA-T23** | Label Studio | Annotate sample training/evaluation records consistently | MLE02 |
| **AIA-T24** | Hugging Face Transformers | Run a compact pretrained model and document model card/licence | SDE02 + MLE01 |

**Resource-aware forks:** Ollama, LM Studio and local model work are optional for learners without capable hardware. AIA-T13 and T14 require AIA-T12 **only when actually running local models**, otherwise use a guided demo. Retrieval exercises can use a tiny in-memory text collection instead of paid vector infrastructure. Learners can enter the coding route directly through AIA-T11 after SDE02 and AIA03; they do **not** need to finish all consumer AI products.

### 12.8 Advanced field software: specialized tool labs

| Tool ID | Tool | Practical lab | Prerequisite |
| --- | --- | --- | --- |
| **MAT-T01** | GeoGebra | Visualize functions, vectors and slope | MAT01 |
| **MAT-T02** | Desmos | Investigate how parameters change a plotted function | MAT01 |
| **MAT-T03** | NumPy / Jupyter | Calculate basic matrix operations with interpretation | MAT02 |
| **AIR-T01** | PyTorch | Fit a small model and save reproducible settings | AIR03 |
| **AIR-T02** | TensorFlow / Keras | Train a compact classifier and explain its limits | AIR03 |
| **AIR-T03** | Hugging Face Datasets | Load, filter and document a licensed sample dataset | AIR02 |
| **AIR-T04** | Hugging Face Transformers | Fine-tune a tiny supported task on modest hardware | AIR03 |
| **AIR-T05** | MLflow | Track two experiments and compare validation metrics | AIR05 |
| **AIR-T06** | Weights & Biases (optional external account) | Compare experiments without leaking private data | AIR05 |
| **DEV-T01** | GitHub Actions | Run tests and a secure dependency check on every change | DEV02 |
| **DEV-T02** | Docker | Build, run and roll back a small containerized service | DEV03 |
| **DEV-T03** | Vercel / another supported platform | Promote a staging build and document rollback | DEV03 |
| **DEV-T04** | Prometheus / basic hosted monitoring | Record uptime and respond to an intentional lab fault | DEV04 |
| **DEV-T05** | Sentry / basic error logging | Reproduce, identify and fix a deliberate demo failure | DEV04 |
| **BLC-T01** | Remix IDE | Compile and test a trivial contract in a sandbox | BLC03 |
| **BLC-T02** | Hardhat / local chain | Run local automated contract tests | BLC03 |
| **FIN-T01** | Payment provider sandbox | Create a fake checkout and inspect callback/webhook events | FIN02 |
| **FIN-T02** | SQLite / PostgreSQL | Record double-entry-style practice ledger movements | FIN01 |
| **FIN-T03** | Postman / curl | Replay safe mock webhooks and test duplicate handling | FIN03 |
| **FIN-T04** | LibreOffice Calc | Match fictional provider statement to internal credits and resolve exceptions | FIN03 |
| **AGR-T01** | KoboToolbox / ODK Collect | Design and use offline-compatible farm observation forms | AGR02 |
| **AGR-T02** | QGIS | Plot synthetic or consented agricultural observations | AGR03 |
| **AGR-T03** | Teachable Machine / sample classification notebook | Demonstrate crop-image classification errors | AGR04 |
| **HLT-T01** | Synthetic FHIR JSON / validation tools | Read a fictional patient resource and validate fields | HLT02 |
| **HLT-T02** | FHIR sandbox / local mock API | Demonstrate consent-aware exchange of fake records | HLT03 |
| **GOV-T01** | Figma / Penpot | Prototype accessible public-service request steps | GOV02 |
| **GOV-T02** | Google Forms / local sample portal | Collect minimal fictional citizen-request data | GOV02 |
| **EDU-T04** | OBS Studio | Record an accessible screencast with captions workflow | EDU02 |
| **IOT-T01** | Tinkercad Circuits / Wokwi simulator | Simulate LED, button and low-voltage sensor | IOT02 |
| **IOT-T02** | Arduino IDE (optional kit) | Read sample sensor values from a safe low-voltage setup | IOT03 |
| **IOT-T03** | ESP32-compatible simulator / development tools | Simulate a basic notification/automation workflow | IOT05 |

The curriculum covers **concept mastery**, **software fluency**, **professional/human skills**, and **portfolio work** independently. Knowing a software menu is not the same as understanding why the method is appropriate.

## 13. Hands-on tutorial depth: from clicking to independent work

A beginner often understands a demonstration and still cannot repeat it later. Every named tool module therefore expands into **six teachable tasks** according to the T.1–T.6 pattern, with screenshots and recovery instructions. Separate each task into its own small lesson file when the interface is complex.

### Worked syllabus example: spreadsheets, from zero

| Lesson ID | Practical lesson | Independent evidence |
| --- | --- | --- |
| **ICT-T10.1** | Open a spreadsheet and point to cells, columns, rows and sheets | Identify B3 and change one cell |
| **ICT-T10.2** | Enter names, quantities and prices | Enter a five-item shop inventory |
| **ICT-T10.3** | Correct errors and format money | Repair two deliberately wrong entries |
| **ICT-T10.4** | Write SUM and basic multiplication formulas | Calculate a small total accurately |
| **ICT-T10.5** | Sort, filter and create one readable chart | Explain what the chart actually shows |
| **ICT-T10.6** | Save, reopen, export and share without leaking data | Deliver a valid PDF and source spreadsheet |
| **ICT-T10-G** | Practical gate | Build a second simple budget unassisted |

### Worked syllabus example: AI assistant, from zero

| Lesson ID | Practical lesson | Independent evidence |
| --- | --- | --- |
| **AIA-T01.1** | Understand what an AI assistant is and what it cannot guarantee | Identify one example of a false answer |
| **AIA-T01.2** | Open ChatGPT where access and age rules allow | Explain safe account and data practices |
| **AIA-T01.3** | Ask a clear question in plain language | Get a useful explanation of a simple concept |
| **AIA-T01.4** | Add context, constraints and desired output | Compare two responses critically |
| **AIA-T01.5** | Ask for a short exercise, then solve it personally | Correct the AI when its response is wrong |
| **AIA-T01.6** | Check external claims and handle sensitive information | Document verification with sources |
| **AIA-T01-G** | Practical gate | Use the assistant for a real learning task without uncritical copying |

**Then**, introduce AIA-T02 (Gemini) as a **separate** tutorial with its own introduction, guided practice, individual challenge, troubleshooting and comparison against the learner's existing skill. Continue one AI tool at a time.

### Worked syllabus example: GIS, from opening software to real analysis

1. **GEO-T03.1:** Open QGIS; identify project, layers, toolbar and map canvas.
2. **GEO-T03.2:** Load an openly licensed sample boundary; explain coordinate reference systems at a beginner level.
3. **GEO-T03.3:** Style boundaries, add a legend, north arrow where useful, scale and source note.
4. **GEO-T03.4:** Save and reopen the project without broken paths.
5. **GEO-T03.5:** Export a legible map PDF and explain what it can and cannot show.
6. **GEO-T03-G:** Recreate a second simple map without guided clicks.
7. **Only after the gate:** Move to GEO-T04 (buffer/area), then GEO-T05 (imagery), then GEO-T06 (NDVI). This prevents satellite tools from being taught as magic buttons.


### Newly authored micro-steps and genuine mastery gates · 21 October 2026

**Spreadsheet:** [ICT-T10.1](tutorials/ICT-T10.1.md) → [ICT-T10.2](tutorials/ICT-T10.2.md) → [ICT-T10.3](tutorials/ICT-T10.3.md) → [ICT-T10.4](tutorials/ICT-T10.4.md) → [ICT-T10.5](tutorials/ICT-T10.5.md) → [ICT-T10.6](tutorials/ICT-T10.6.md) → [ICT-T10-G](tutorials/ICT-T10-G.md). Each item is a separate file; the gate requires a fresh fictional budget, working formulas, checked output and observed source/PDF export.

**AI assistant:** [AIA-T01.1](tutorials/AIA-T01.1.md) → [AIA-T01.2](tutorials/AIA-T01.2.md) → [AIA-T01.3](tutorials/AIA-T01.3.md) → [AIA-T01.4](tutorials/AIA-T01.4.md) → [AIA-T01.5](tutorials/AIA-T01.5.md) → [AIA-T01.6](tutorials/AIA-T01.6.md) → [AIA-T01-G](tutorials/AIA-T01-G.md). Every task distinguishes an independently verified response from an untested model answer. Study mode and provider controls differ by account/context.

**QGIS:** [GEO-T03.1](tutorials/GEO-T03.1.md) → [GEO-T03.2](tutorials/GEO-T03.2.md) → [GEO-T03.3](tutorials/GEO-T03.3.md) → [GEO-T03.4](tutorials/GEO-T03.4.md) → [GEO-T03.5](tutorials/GEO-T03.5.md) → [GEO-T03-G](tutorials/GEO-T03-G.md). Learners practise invented longitude/latitude coordinates, category symbols, portable QGIS projects and accessible PDF maps before an independent gate.

**All manuscript files exist; no real novice, software-version or classroom competency sign-off is implied.** See [QA backlog](docs/QA_TASKS_2026-10-21.md), [manifest generator](scripts/build_curriculum_manifest.py) and [rights policy](docs/CONTENT_RIGHTS_AND_PRACTICE_DATA_POLICY.md).

### Practice across skill levels

| Stage | Guided assistance | Assignment | Advance when... |
| --- | --- | --- | --- |
| **Observe** | Full demonstration with screenshots/video | Name the goal and steps | Learner understands the outcome |
| **Imitate** | Instructor walks alongside learner | Recreate exact result | Learner completes task with help |
| **Repeat** | Hints, not step-by-step solution | Same skill, different data | Learner completes it independently |
| **Transfer** | Minimal prompting | Use skill in a fresh situation | Learner explains choices and errors |
| **Deliver** | Peer review and feedback | Project for a realistic need | Artifact works, is safe, explainable and reproducible |

For every tool, provide: **getting-started lesson, task lessons, a mastery gate, troubleshooting, a printable cheat sheet, and a phone/low-bandwidth or simulated alternative** when feasible.

### Rules for naming and tracking software lessons

- IDs must be stable: e.g. AIA-T01 is ChatGPT, AIA-T01.1 is its first sublesson, and AIA-T01-G is its tool gate.
- Do not silently reuse IDs if products change. Mark obsolete products as retired and provide a migration mapping.
- **Tool prerequisites:** tool lessons depend on the conceptual module shown in the tables; advanced tools inherit the specialization prerequisites.
- **Not every listed tool is compulsory.** Core skill outcomes can be satisfied by equivalent tools where the graph says "or" or where access constraints demand a substitute.
- Mark each tool as **core**, **optional**, or **resource-gated** in its eventual lesson metadata. The tables show sequencing, not a mandate to buy everything.
- Use **small sample files** supplied with the lesson, so the learner does not waste time searching for assets.
- Tutor comments should name the failed subskill and direct the learner to its exact recovery lesson.
- The expanded catalogue began as a plan; its 206 named software-practice IDs now have matching tutorial files in the current tree. Keep authoring status separate from tool execution, technical review and novice validation.

## 14. Publishing, completeness and quality control (expanded)

Before adding a node, check: prerequisite path from Z01; target learner; one everyday analogy; one learning outcome; software/hardware access; a mini-project; a mastery test; recovery path; privacy/safety/accessibility; free or offline alternative; and links to the next useful modules.

**Lesson publishing sequence:** planned → drafting → novice review → technical review → published → periodically revalidated. The original per-module status meanings in Section 10 still apply.

### Curriculum coverage dashboard (planning, not completion)

| Scope | Planned design in v0.2 | Publication reality |
| --- | --- | --- |
| Shared beginning | Z, I, F, E levels and gates | Unpublished |
| Original specialties | 18 named specializations with capstones | Unpublished |
| Newly included specialties (v0.2) | 16 named specializations with capstones | Unpublished |
| Additional specialties (v0.3) | 3 tracks: HWS, CSC and SFT | Unpublished |
| Cross-cutting foundations (v0.3) | LRN, DCL and SFT practical skills across levels | Unpublished |
| Total specialization choices | **37 tracks**, with bridges and independent final projects | Unpublished |
| App-specific practice | Individual software tutorial IDs across beginner, software, data, creative, business, AI and advanced tool areas | Unpublished |
| Minimum per-tool depth | T.1–T.6 plus practical gate where appropriate | Templates/plans only |
| Data-flow diagrams | Overall and Level 1 DFD below | Diagram specification in this file |

**Careful counting:** v0.3 expands the catalogue from **183 to 206 unique named software-practice tutorial IDs** (12 SFT, 6 HWS and 5 CSC additions); all 206 now have matching files. The 20 fine-grained sublesson files currently cover spreadsheets (ICT-T10), AI assistant literacy (AIA-T01) and QGIS (GEO-T03). The T.1–T.6 pattern is a depth guide, not a requirement to create six separate files for every tool. Use the [manifest generator](scripts/build_curriculum_manifest.py) and [tree snapshot](curriculum/manifest_snapshot_2026-10-21.json); technical and novice validation remains separate.

**Original writing waves:** ICT labs, F/E samplers, AIA-T01 and ICT-T10 micro-sequences, and specialty capstones are now represented by written files. The current priority is content correctness, prerequisite accuracy, actual tool/version checks, accessibility and novice review. Do not infer validation from coverage.

### Authoring template for every new node

~~~text
Module ID:
Title:
Field / level:
Status: planned | drafting | review | published | needs-update
Core / optional / resource-gated:
Direct prerequisites (IDs):
Plain-English learning outcome ("I can..."):
Why this matters:
Everyday analogy:
Software and platform requirements:
Free / offline / low-data alternative:
Vocabulary:
Guided demonstration:
Repeat-with-different-data exercise:
Independent task and expected output:
Common errors + recovery:
Assessment and pass evidence:
Ethics / security / accessibility:
Next nodes:
Reviewed by / last checked:
~~~

**Governance:** Keep foundational lessons stable and easy to navigate. Add specialized tool versions and electives without breaking learners' existing routes. Periodically retire stale tutorials with a replacement link instead of quietly changing their meanings.

## 15. Curriculum gap audit: what v0.2 did not yet adequately teach

**Version 0.3 gap assessment:** The 34-track graph offers breadth, but skills do not become employable simply because learners can operate software. The gaps below are promoted to **real prerequisite nodes, practice activities, cross-track exercises and assessment criteria**, rather than another "future topics" list.

| Gap | What was underdeveloped | v0.3 remedy | Where it belongs |
| --- | --- | --- | --- |
| Human skills | Communication, emotional intelligence, confidence, conflict resolution, teamwork | **SFT01–SFT30**, grouped by learner stage, plus **SFT-C** | All levels; optional full SFT specialty |
| Learning to learn | Goal-setting, reading instructions, memory, note-taking and overcoming confusion | **LRN01–LRN08** with recovery and independent study checkpoints | From L0 through L5 |
| Critical media literacy | Evidence quality, misinformation, digital citizenship and online conduct | **DCL01–DCL08** linked to I03, I10, F10 and AIA03 | Shared foundation and all specializations |
| Physical computing | Maintaining devices, diagnosing hardware and safely handling printers/peripherals | **HWS01–HWS07** and tool labs | New technical support specialty |
| Computer science depth | Algorithmic reasoning, structures, complexity, systems and abstraction | **CSC01–CSC07** and software labs | New CS specialty and bridge to advanced software |
| Real project behaviour | Handling requirements, meetings, deadlines, peer review, change requests and customer feedback | Role-based team capstones and SFT practice gates | Across all specialty projects |
| Learner support | Learners stuck in a prerequisite, limited devices, language or accessibility challenges | Explicit diagnostic, recovery, mentoring and flexible-access protocol | Across teaching operations |
| Assessment trust | Unclear evidence for soft skills, masteries and credentials | Rubrics, project evidence, assessor review, reasonable adjustments and credential policy | All levels |
| Community relevance | Too few tasks grounded in local needs, users and realistic constraints | Contextual project briefs, safe field data and community stakeholder feedback | Samplers and capstones |
| Curriculum integrity | Manual cross-references, prerequisites that may be stale, no systematic impact checks | Registry and graph validation rules | Curriculum maintenance |

**What we are not adding as separate tracks:** Cybersecurity, GIS, office apps, data literacy, research, marketing and AI already have full pathways. We strengthen their practical and human dimensions rather than duplicating names for inflated counts.

### Foundational learner-support modules: LRN (learning how to learn)

These are **cross-cutting foundations**, not a new specialization. They are deliberately practical and introduce study skills before learners feel overwhelmed.

| ID | Best entry stage | Specific learner outcome | Practice and evidence |
| --- | --- | --- | --- |
| **LRN01** | L0, after Z03 | Ask for help, describe a difficulty and retry calmly | Tell the tutor what went wrong using one sentence or an agreed communication method |
| **LRN02** | L0, after Z04 | Follow short written, pictured or spoken instructions | Complete a three-step device task and explain it back |
| **LRN03** | L1, after I01 | Keep a learning notebook and organize practice files | Store one note, screenshot and corrected example |
| **LRN04** | L1, after I11 | Plan short learning sessions and breaks | Follow a realistic weekly practice schedule |
| **LRN05** | L2, after F01 | Learn through recall, spaced practice and interleaving | Revisit a skill later on different example data |
| **LRN06** | L2, after F12 | Read unfamiliar explanations and identify what is not understood | Annotate instructions and formulate two useful questions |
| **LRN07** | L3, after FG | Set goals, monitor progress and choose recovery lessons | Keep a skills journal showing a corrected error |
| **LRN08** | L4/L5 | Independently learn, assess and document a new tool | Complete an unfamiliar but safe mini-project with sources |
| **LRN-G** | L3 onward | Study independence | Demonstrate a previously taught skill after a delay without step-by-step hints |

**Dependencies:** Z03 → LRN01; Z04 → LRN02; I01 → LRN03; I11 → LRN04; F01 → LRN05; F12 → LRN06; FG → LRN07 → LRN08. LRN-G uses evidence from the learner's primary path. Recovery is not punishment; learners may repeat and re-enter at a comfortable pace.

**Authored learner-support modules:** [LRN-G: Study Independence Gate](tutorials/LRN-G.md), [LRN01](tutorials/LRN01.md), [LRN02](tutorials/LRN02.md), [LRN03](tutorials/LRN03.md), [LRN04](tutorials/LRN04.md), [LRN05](tutorials/LRN05.md), [LRN06](tutorials/LRN06.md), [LRN07](tutorials/LRN07.md) and [LRN08](tutorials/LRN08.md). The full written LRN strand is authored; live learner validation remains outstanding.

### Digital citizenship and media reasoning: DCL

Teaching people to search the internet is not enough; they must learn what deserves trust and how to behave responsibly online.

| ID | Stage | Essential skill | Independent practice |
| --- | --- | --- | --- |
| **DCL01** | L1 | Separate a claim, opinion, advertisement and verifiable fact | Sort example statements and explain the difference |
| **DCL02** | L1 | Evaluate a website's purpose, source and date | Compare two harmless sources and identify missing evidence |
| **DCL03** | L2 | Spot manipulation, false urgency, clickbait and misleading images | Review a fictional forwarded-message scenario |
| **DCL04** | L2 | Understand copyright, citation, licensing, plagiarism and attribution | Credit images and sources correctly in a small presentation |
| **DCL05** | L2 | Demonstrate respectful online conduct, consent and boundaries | Rewrite a harmful group message constructively |
| **DCL06** | L2 | Differentiate association, correlation, causation and uncertainty | Critique one misleading graph or claim |
| **DCL07** | L3 | Verify AI-generated or synthetic media and understand deepfake risks | Record a cautious verification checklist |
| **DCL08** | L4/L5 | Consider technology's consequences for users, communities and the environment | Write a brief ethical-impact note for a capstone |
| **DCL-G** | L3 onward | Evidence-based digital judgement | Investigate a fictional claim, cite sources and communicate an appropriately uncertain conclusion |

**Dependencies:** I03 + I10 → DCL01 → DCL02; F04 + F10 → DCL03 → DCL04 → DCL05 → DCL06 → DCL07 → DCL08. Gate DCL-G requires DCL01–DCL07. DCL08 is then reinforced in advanced projects.

**Authored DCL lessons:** [DCL01](tutorials/DCL01.md) → [DCL02](tutorials/DCL02.md) → [DCL03](tutorials/DCL03.md) → [DCL04](tutorials/DCL04.md) → [DCL05](tutorials/DCL05.md) → [DCL06](tutorials/DCL06.md) → [DCL07](tutorials/DCL07.md) → [DCL08](tutorials/DCL08.md), with [DCL-G: Evidence-Based Digital Judgement Gate](tutorials/DCL-G.md). The full written DCL strand is authored; live learner validation remains outstanding.

## 16. Soft skills are a mandatory parallel learning strand

**Central rule:** Soft skills run **alongside** technical lessons. They are not a standalone "motivational talk," nor an obstacle preventing a learner from opening a spreadsheet. Learners regularly practise communication, listening, thinking, collaboration, emotional awareness and ethical decisions while they use real tools. For a career in coaching, communication, facilitation or customer-facing management, learners may also take the complete **SFT specialization**.

**Teaching rules:**
- Teach the **observable action**, not vague traits such as "good personality." Use "restated a client's requirement correctly," not "is confident."
- Explain the behaviour, demonstrate it, role-play or practise in a realistic case, then review and repeat.
- Assess communication through *several acceptable modes*: spoken, signed, typed, assisted or recorded, as appropriate to the skill; never assume eye contact, accent, social ease, extraversion or public speaking comfort equals competence.
- Offer small-pair practice before large-group activities. Provide clear opt-outs from public personal disclosure and emotionally intrusive role-plays.
- Do not reward obedience or penalize neurodivergence, shyness, disability, language background or culturally different but respectful expression.
- Teach accountability and constructive feedback without humiliation or forced personal storytelling.
- Keep case studies age-appropriate; do not use real client details in role-play without permission.
- Evaluate with evidence on a rubric and opportunities to retry, not with arbitrary personality scores.

### SFT Stage A: Confidence and interpersonal basics (L0/L1)

| ID | Skill | First practice | Demonstration of mastery |
| --- | --- | --- | --- |
| **SFT01** | Self-expression and asking for help | Describe a device problem to a partner or tutor | Gives a useful description of a problem and request |
| **SFT02** | Active listening | Listen to three short instructions and paraphrase them | Accurately reflects the task without inventing details |
| **SFT03** | Respect, empathy and boundaries | Help a peer who made a simple mistake | Offers respectful support without blame |
| **SFT04** | Basic confidence and self-efficacy | Show a small task learned today | Attempts a new task and asks for support when needed |
| **SFT05** | Personal responsibility and honesty | Report a mistake in a practice file | Describes what happened and corrects it |
| **SFT06** | Time awareness and reliability | Agree on one small practice deadline | Communicates progress or renegotiates when necessary |
| **SFT-G1** | **Foundation gate** | Complete a shared file activity with one peer | Clear communication, basic respect, ownership |

**Preconditions:** Z03 → SFT01; Z04 → SFT02–SFT04; I01 → SFT05–SFT06. SFT-G1 should normally be completed by the end of L1; it is supported by reasonable adjustments.

### SFT Stage B: Thinking and working with people (L2)

| ID | Skill | First practice | Demonstration of mastery |
| --- | --- | --- | --- |
| **SFT07** | Clear oral, written and visual communication | Explain a process to a beginner using words or diagrams | Listener/reader understands and can repeat it |
| **SFT08** | Critical thinking and evidence | Ask what supports a claim before accepting it | States evidence, assumptions and uncertainty |
| **SFT09** | Practical problem-solving | Break a school/shop problem into smaller decisions | Offers two feasible approaches and their trade-offs |
| **SFT10** | Creative thinking | Generate three ways to reduce a recurring inconvenience | Produces and tests one useful alternative |
| **SFT11** | Emotional awareness and self-regulation | Notice frustration during a difficult practice | Uses a constructive coping strategy or requests a break |
| **SFT12** | Collaboration and role clarity | Work in a pair with assigned responsibilities | Delivers their contribution and explains dependencies |
| **SFT13** | Constructive feedback | Review a peer's draft using evidence | Gives specific, respectful, actionable suggestions |
| **SFT14** | Receiving correction and improving work | Revise a small artifact after feedback | Shows what changed and why |
| **SFT15** | Decision-making and prioritization | Choose tasks under a limited time or resource budget | States criteria and rational trade-offs |
| **SFT16** | Personal organization and initiative | Plan, track and finish a small independent task | Keeps progress notes and follows through |
| **SFT-G2** | **General foundation gate** | Solve and present a small community problem in a pair | Evidence of thinking, role-sharing and responsive revision |

**Preconditions:** F01 + F12 → SFT07, SFT09, SFT12, SFT13, SFT14, SFT16; F04 + DCL02 → SFT08; F08 + F09 → SFT10; SFT01–SFT06 → SFT11; F11 → SFT15. SFT-G2 uses SFT07–SFT16. Behavioural accommodations must preserve the task's outcome rather than a single performance style.

**Authored SFT modules:** [SFT01](tutorials/SFT01.md) → [SFT02](tutorials/SFT02.md) → [SFT03](tutorials/SFT03.md) → [SFT04](tutorials/SFT04.md) → [SFT05](tutorials/SFT05.md) → [SFT06](tutorials/SFT06.md) → [SFT-G1](tutorials/SFT-G1.md) → [SFT07](tutorials/SFT07.md) → [SFT08](tutorials/SFT08.md) → [SFT09](tutorials/SFT09.md) → [SFT10](tutorials/SFT10.md) → [SFT11](tutorials/SFT11.md) → [SFT12](tutorials/SFT12.md) → [SFT13](tutorials/SFT13.md) → [SFT14](tutorials/SFT14.md) → [SFT15](tutorials/SFT15.md) → [SFT16](tutorials/SFT16.md) → [SFT-G2](tutorials/SFT-G2.md) → [SFT17](tutorials/SFT17.md). Stage B is complete in writing and Stage C has begun; live learner validation remains outstanding.

### SFT Stage C: Workplace readiness and community interaction (L3)

| ID | Skill | First practice | Demonstration of mastery |
| --- | --- | --- | --- |
| **SFT17** | Professional writing and messaging | Write a clear status update and follow-up email | Reader can tell action, owner and deadline |
| **SFT18** | Presentation and explanation | Present a three-minute product idea or accessible equivalent | Conveys problem, evidence and proposed solution |
| **SFT19** | Collaboration across differences | Resolve a misunderstood responsibility | Restates each perspective and agrees on next steps |
| **SFT20** | Conflict resolution and difficult conversations | Role-play a missed delivery without personal attacks | Separates facts, feelings, interests and repair steps |
| **SFT21** | Customer service and complaint handling | Reply to a fictional customer complaint | Acknowledges issue, provides truthful next action |
| **SFT22** | Adaptability and learning from failure | Change an approach after a failed small experiment | Explains adjustment based on feedback |
| **SFT-G3** | **Exploration gate** | Conduct a brief team demo, discussion and feedback cycle | Clear, respectful interaction and documented improvements |

**Preconditions:** SFT-G2 + at least one E-level sampler → SFT17–SFT22 → SFT-G3. The full EG exploration decision can be completed alongside SFT-G3, rather than requiring two separate high-pressure assessments.

**Authored Stage C:** [SFT17](tutorials/SFT17.md) → [SFT18](tutorials/SFT18.md) → [SFT19](tutorials/SFT19.md) → [SFT20](tutorials/SFT20.md) → [SFT21](tutorials/SFT21.md) → [SFT22](tutorials/SFT22.md) → [SFT-G3](tutorials/SFT-G3.md). Stage C is complete in writing; live validation remains outstanding.

### SFT Stage D: Leadership, negotiation and professional growth (L4/L5)

| ID | Skill | First practice | Demonstration of mastery |
| --- | --- | --- | --- |
| **SFT23** | Leadership without intimidation | Coordinate a tiny task with defined roles | Team understands purpose and shared decisions |
| **SFT24** | Facilitation and effective meetings | Prepare agenda, moderate discussion and summarize actions | An accessible record of decisions and owners exists |
| **SFT25** | Negotiation and ethical persuasion | Agree a fictional service scope and price | Reaches a transparent, voluntary agreement or respectful no-deal |
| **SFT26** | Stakeholder management and expectation setting | Communicate delays and options for a project | Stakeholders have accurate, timely information |
| **SFT27** | Ethical judgement and integrity | Handle a request to falsify results in a scenario | Chooses an honest, safe escalation path |
| **SFT28** | Mentoring, coaching and teaching peers | Support a beginner without taking over their task | Learner completes the task with increasing independence |
| **SFT29** | Resilience, constructive stress management and boundaries | Plan a realistic recovery after a failed deliverable | Identifies support, rest, priorities and next action |
| **SFT30** | Cross-cultural collaboration and inclusive teamwork | Work on a case involving language and access differences | Ensures participation without stereotypes or exclusion |
| **SFT-C** | **Professional soft-skills capstone** | Facilitate a realistic team/client project end-to-end | Demonstrates communication, ethics, feedback, conflict handling and documented delivery |

**Preconditions:** SFT-G3 + at least one domain sampler → SFT23–SFT30 → SFT-C. **SFT-C is optional as a stand-alone specialization** but all domain capstones must include the smaller cross-cutting soft-skills evidence described below.

**Authored Stage D and capstone:** [SFT23](tutorials/SFT23.md) → [SFT24](tutorials/SFT24.md) → [SFT25](tutorials/SFT25.md) → [SFT26](tutorials/SFT26.md) → [SFT27](tutorials/SFT27.md) → [SFT28](tutorials/SFT28.md) → [SFT29](tutorials/SFT29.md) → [SFT30](tutorials/SFT30.md) → [SFT-C](tutorials/SFT-C.md). The full written SFT strand is authored; live learner/gate/capstone validation remains outstanding.

### SFT learning graph: parallel, not postponed

~~~mermaid
flowchart LR
    L0["L0: Device confidence"] --> L1["L1: Essential ICT"] --> L2["L2: Technology foundation"] --> L3["L3: Explore fields"] --> L4["L4: Specialize"] --> L5["L5: Portfolio & next step"]
    L0 --> S1["SFT01–SFT04"]
    L1 --> S1
    S1 --> S2["SFT05–SFT06, Gate 1"]
    L2 --> S3["SFT07–SFT16, Gate 2"]
    S2 --> S3
    S3 --> S4["SFT17–SFT22, Gate 3"]
    L3 --> S4
    S4 --> S5["SFT23–SFT30"]
    L4 --> S5
    S5 --> SC["SFT-C: optional deep specialization"]
    S4 --> P["Human-skills evidence in every domain capstone"]
    S5 --> P
    L5 --> P
~~~

**Accessibility:** The graph shows when skills are introduced, **not** a requirement to pass social-behaviour assessments before being allowed to learn technical subjects. Provide coaching, accommodations and multiple ways to demonstrate the same competence.

### Assessing soft skills without a personality test

Use this evidence-based four-level rubric for each explicitly taught behaviour:

| Level | Meaning | Example for active listening |
| --- | --- | --- |
| **1. Supported** | Learner attempts skill with clear prompts | Repeats part of a requirement when coached |
| **2. Developing** | Learner performs part of the behaviour independently | Summarizes most requirements but misses one |
| **3. Demonstrated** | Learner performs the defined task independently in an accessible format | Restates requirement and confirms a missing detail |
| **4. Transferable** | Learner applies the same behaviour in an unfamiliar situation | Uses clarification appropriately with a new client scenario |

Keep a **short narrative record** and artifacts rather than an aggregate "confidence percentage." Reassess after feedback; avoid ranking or shaming. Support multiple modes of communication.

### Software-backed soft-skills labs: one practical tool at a time

Human skills are not learned by clicking through productivity apps, but digital tools can give learners **real practice contexts**.

| Tool ID | Tool or environment | Real interpersonal task | Prerequisite |
| --- | --- | --- | --- |
| **SFT-T01** | Notes / document editor | Write a calm clarification and describe a problem | SFT01 |
| **SFT-T02** | Email client (Gmail or alternative) | Compose a clear professional follow-up | SFT17 |
| **SFT-T03** | Google Docs comments / offline peer review | Give constructive feedback on a sample draft | SFT13 |
| **SFT-T04** | Google Meet / Teams / face-to-face simulation | Practise listening, turns, agendas and summaries | SFT24 |
| **SFT-T05** | Trello / paper task board | Agree roles, assign tasks and report status | SFT12 |
| **SFT-T06** | Slides / accessible presentation method | Explain a simple proposal clearly | SFT18 |
| **SFT-T07** | Spreadsheet | Estimate effort and negotiate a small project scope | SFT25 |
| **SFT-T08** | Canva / diagramming tool | Explain a problem using a visual rather than a speech | SFT07 |
| **SFT-T09** | Sample support inbox / offline role-play | Acknowledge and resolve a fictional complaint | SFT21 |
| **SFT-T10** | Shared decision log / plain text | Document disagreement, options and agreement | SFT20 |
| **SFT-T11** | Calendar / planner / paper timetable | Communicate workload and realistic deadlines | SFT06 |
| **SFT-T12** | Simple teaching screen recording / in-person demo | Coach a peer while preserving their independence | SFT28 |

**All 12 SFT tool-context lessons have standalone Markdown files.** Offline role-play, paper tasks or equivalent accessible formats remain valid where accounts, bandwidth, hardware or disability make a platform unsuitable; live tool operation and novice validation are still separate checks.

### Attach soft skills to technical capstones

| Specialization family | Required example of human-skills evidence | Suggested IDs |
| --- | --- | --- |
| Web, software, mobile, databases, DevOps, computer science | Client requirements, status updates, peer review, honest incident report | SFT07, SFT13, SFT17, SFT26 |
| AI, ML, data science, data analysis, research, mathematics | Critical examination of evidence, communicating uncertainty, handling correction | SFT08, SFT14, SFT18, SFT27 |
| Graphic design, UI/UX, media, games and accessibility | User interview, constructive critique, revisions, inclusive collaboration | SFT03, SFT10, SFT13, SFT30 |
| Business, marketing, finance, administration and career development | Listening, negotiation, service recovery and transparent reporting | SFT02, SFT17, SFT21, SFT25 |
| GIS, agriculture, health, public services, education and technical support | Community communication, empathy, accessible explanation and ethical decisions | SFT03, SFT19, SFT27, SFT28 |
| Cybersecurity, network operations, IoT and hardware | Clear troubleshooting notes, respectful customer communication and safe escalation | SFT05, SFT09, SFT17, SFT27 |

Do not hold software learners hostage to irrelevant subjective "personality ratings": assess the subset of behaviours genuinely required by the role, with equivalent accessible demonstrations.

## 17. Three additional specializations: total now 37

These correct substantive gaps while keeping the existing 34 tracks intact.

### HWS: Computer hardware, maintenance and technical support

**Entry bridge:** ZG + IG + NET01 (network fundamentals); SFT01 and SFT21 recommended for customer-facing support.

| ID | Topic | Hands-on outcome |
| --- | --- | --- |
| **HWS01** | Computers, components, ports, storage, RAM and peripherals | Name basic parts and explain their functions |
| **HWS02** | Safe work, ergonomics, static electricity and fault recording | Complete a low-risk inspection checklist |
| **HWS03** | Operating system setup, updates, drivers and storage management | Restore a deliberately misconfigured setting on a supervised test device |
| **HWS04** | Printers, scanners, keyboards, connectivity and common device errors | Diagnose a fictional printer/driver problem without guessing |
| **HWS05** | Malware awareness, backup, restoration and data privacy | Safely restore a disposable practice file |
| **HWS06** | Troubleshooting method, logs, decision trees and customer communication | Write a clear, repeatable issue-resolution report |
| **HWS07** | Repair-or-replace decisions, service quality, e-waste and responsible disposal | Compare repair costs and document safe handover |
| **HWS-C** | **Capstone:** support a fictional office with several device faults | Deliver issue tickets, resolutions and a recovery checklist |

**Chain:** ZG + IG + NET01 → HWS01 → HWS02 → HWS03 → HWS04 → HWS05 → HWS06 → HWS07 → HWS-C.

**Safety:** Learners must not work inside mains power supplies, CRTs, damaged lithium batteries or live high-voltage equipment. Physical repair is simulated or supervised by qualified staff with appropriate equipment. Respect device ownership and protect personal data.

**Software tool labs:** HWS-T01 (Windows Device Manager: inspect a practice driver); HWS-T02 (Windows Settings / Update: safe update and restore); HWS-T03 (Print queue: inspect, cancel and test a job); HWS-T04 (disk/backup tools: practice recovery of non-sensitive files); HWS-T05 (event/log viewer: record evidence without indiscriminately deleting system logs); HWS-T06 (ticket tracker or spreadsheet: document support request and closeout).

### CSC: Computer science and algorithmic foundations

**Entry bridge:** F02 + F03 + SDE02; MAT01 before advanced mathematical reasoning.

| ID | Topic | Hands-on outcome |
| --- | --- | --- |
| **CSC01** | Information representation, bits, encodings and computational models | Explain text and number representation with examples |
| **CSC02** | Algorithms, inputs, outputs, correctness and test cases | Compare two algorithms solving the same everyday task |
| **CSC03** | Lists, stacks, queues, maps, graphs and data representations | Implement a small queue or catalog |
| **CSC04** | Time/space complexity and performance intuition | Measure growth of a simple search process |
| **CSC05** | Decomposition, recursion, abstraction and interfaces | Refactor a large task into manageable functions |
| **CSC06** | Operating systems, concurrency, networking and databases in context | Explain how a real request travels through components |
| **CSC07** | Security, reliability, testing and responsible computing | Defend a small design with explicit trade-offs |
| **CSC-C** | **Capstone:** small algorithmically interesting program | Show correctness tests, performance notes and written explanation |

**Chain:** F02 + F03 + SDE02 → CSC01 → CSC02 → CSC03 → CSC04 → CSC05 → CSC06 → CSC07 → CSC-C. CSC04 benefits from MAT01, but no advanced mathematics is forced on beginners at entry.

**Authored CSC sequence:** [CSC01](tutorials/CSC01.md) → [CSC02](tutorials/CSC02.md) → [CSC03](tutorials/CSC03.md) → [CSC04](tutorials/CSC04.md) → [CSC05](tutorials/CSC05.md) → [CSC06](tutorials/CSC06.md) → [CSC07](tutorials/CSC07.md) → [CSC-C](tutorials/CSC-C.md). The full written CSC specialization is authored; live learner validation remains outstanding.

**Software tool labs:** CSC-T01 (Scratch: visual algorithm); CSC-T02 (Thonny/Python: inspect code execution); CSC-T03 (VS Code debugger: breakpoints and variables); CSC-T04 (Python timeit or benchmark script: measure search cost); CSC-T05 (draw.io / diagrams.net: diagram data structures and architecture).

### SFT: Communication, teamwork, leadership and human development

**Entry bridge:** From L0; there is no software prerequisite.

The **SFT full specialization** follows SFT01–SFT30 and ends at SFT-C, designed for people interested in facilitation, management, mentoring, support, training, entrepreneurship and collaborative technical work. Its first three stages remain universal practice opportunities for learners on *all* tracks. This avoids treating humanity like a software plugin.

### New specialty graph

~~~mermaid
flowchart TD
    ZERO["From zero: Z + I foundations"] --> FD["F shared foundation"]
    FD --> EX["E field exploration"]
    EX --> OLD["34 existing technical / professional tracks"]
    ZERO --> SFT["SFT01–SFT06: interpersonal basics"]
    SFT --> SF2["SFT07–SFT16: thinking and teamwork"]
    SF2 --> SF3["SFT17–SFT22: practical workplace skills"]
    SF3 --> SF4["SFT23–SFT30: leadership, negotiation, ethics"]
    SF4 --> SFC["SFT specialization capstone"]
    EX --> HWS["HWS: hardware and technical support"]
    EX --> CSC["CSC: computer science"]
    HWS --> P["Integrated real-world capstones"]
    CSC --> P
    OLD --> P
    SF3 --> P
    P --> NEXT["Portfolio + feedback + further learning"]
~~~

### Updated total and status

- **Existing 34 tracks** remain.
- **HWS, CSC and SFT** add **3 explicit specializations**.
- **Total: 37 catalogued specialization tracks**, all with practical capstone routes represented in the curriculum and current manuscript inventory.
- **LRN and DCL** are mandatory/shared *strands*, not inflated into additional specializations.
- **SFT includes 30 teachable skill nodes, three intermediate gates and one specialist capstone.**
- The v0.3 lesson/tool additions now have authored Markdown files in the current tree; technical, accessibility and novice validation remain pending.

## 18. Make the graph deliver actual learning, not just headings

### 18.1 Entry and progression policy

Start with a **gentle practical diagnostic**, not a literacy-heavy written admission test. Note device access, language preferences, accessible communication modes, existing skills, time constraints and goals. Avoid collecting unnecessary identity or sensitive personal details.

1. **Orient:** learner demonstrates a safe, simple task (or receives a guided demonstration).
2. **Place:** map demonstrated competencies to Z/I/F nodes; bypass prerequisites already competently demonstrated.
3. **Teach:** deliver concept, single-tool practice and one relevant human skill.
4. **Practise:** first guided, then independent, then a slightly changed example.
5. **Review:** record the exact demonstrated skill, error and improvement.
6. **Recover:** if blocked, return to the specific missing subskill with a fresh demonstration.
7. **Advance:** open only the next concept/tool dependencies needed for the selected path.
8. **Apply:** conclude with portfolio work that combines a technical outcome and collaboration.
9. **Revisit:** recommend a delayed practice check and personal growth plan.

An optional **tutor-led practice group** is particularly important for beginners with limited access. Peer support is encouraged but should not give fellow learners uncontrolled access to private information.

### 18.2 Four evidence dimensions for each specialization

| Dimension | What must be independently demonstrated | What must not count |
| --- | --- | --- |
| **Concept understanding** | Explain why a method works and when it is appropriate | Repeating definitions with no comprehension |
| **Software/tool fluency** | Launch, perform, save/export, troubleshoot and repeat a real task | Watching a demonstration |
| **Human/professional behaviour** | Communicate clearly, take feedback and make an ethical choice within a realistic task | Personality, accent, extraversion or eye contact |
| **Independent delivery** | Complete a capstone, show test evidence and explain limitations | Copying an unverified template |

**All dimensions must be assessed, with suitable accommodations, but can use different evidence formats.** Keep tool fees and high-end hardware optional where another accessible route can prove the same skill.

### 18.3 Learning operations and credential integrity

- **Learner progress:** track stable learner pseudonymous ID, module ID, attempt date, evidence reference, assessor, skill result and next recommended lesson; secure access and retention.
- **Support:** tutors can offer one-to-one recovery, alternative media, offline kits, printed practice sheets and borrowed devices where available. Record educational support needs minimally and only with appropriate privacy protections.
- **Mastery rubric:** use supported / developing / demonstrated / transferable, with skill-specific examples and repeat opportunities.
- **Certificate policy:** do not issue claims of accredited professional qualifications without real accreditation. A course-completion record means only the listed modules and assessments have been passed.
- **Portfolio proof:** prefer working artifacts, process screenshots, tests, source documentation and explanation, not decorative certificates alone.
- **Team projects:** track individual contributions so a strong teammate cannot conceal another learner's unmet prerequisite.
- **Versioning:** each tutorial records tool version, access mode, last verification date, screenshots version and whether it is currently working.
- **Curriculum QA:** before publishing changes, check duplicate IDs, invalid prerequisite references, dependency cycles, inaccessible mandatory tools, misleading completion claims and outdated links.
- **Regional realism:** sample activities can use Nigerian classrooms, shops, farms, SMEs, government offices and local challenges. They must not assume every learner has a laptop, unlimited data or a subscription.
- **Privacy and consent:** use synthetic public data by default. Avoid storing real personal health details, IDs, credentials, children's photos and confidential client material in learning systems.

### 18.4 Learner scenarios that test the graph

| Entry situation | Allowed path | Supporting adaptation |
| --- | --- | --- |
| Learner has only an Android phone | Z → I phone-compatible lessons → F/E → phone-accessible specialty exercises | Paper, browser and cloud-free practice alternatives where possible |
| Learner finds technical vocabulary difficult | Z/I → illustrated F → one E sampler at a time | Plain language, glossary, voice or bilingual support if available |
| Learner is excellent with spreadsheets but cannot code | Demonstrate I07/DAN02 → L2 gaps → DAN → optional SDE02 → DSC | Bypass already-mastered lessons; add programming bridge |
| Learner can code but struggles with clients | Confirm technical competence → SFT17/SFT21/SFT26 + specialty project | Explicit role-play and feedback without restarting ICT |
| Learner is interested in AI but has a weak laptop | F10 → AIA literacy route → lightweight API/demo or tiny datasets | No forced local large-model setup |
| Learner wants to repair computers | Z/I + NET01 → HWS + SFT21 | Supervised physical work and safe device practices |
| Learner prefers non-verbal communication | Complete concepts and projects using typed, signed, visual or assistive methods where valid | Assess clarity and outcomes, not conventional speech style |

### 18.5 Future machine-readable curriculum registry (design only)

A later companion file such as `curriculum/modules.json` can make the graph verifiable and support an LMS. **It does not exist merely because it is named here.**

~~~json
{
  "id": "SFT17",
  "title": "Professional writing and messaging",
  "strand": "soft-skills",
  "level": "L3",
  "prerequisites": ["SFT-G2"],
  "recommended_with": ["E06", "WEB05", "BUS05"],
  "status": "planned",
  "outcome": "Write a clear update with action, owner and deadline",
  "evidence": ["realistic-mock-email", "peer-feedback"],
  "access_modes": ["typed", "dictated", "assistive"],
  "tool_lessons": ["SFT-T02"]
}
~~~

Other required fields: objective, location of the actual lesson, concept references, tools, tool gate, alternative path, skill rubric, capstone link, reviewers, last-tested date, and safety/accessibility notes.

**Automatable checks:** unique ID; no missing local references; acyclic strict prerequisite edges; at least one path from Z01 or eligible demonstrated entry to every track; each specialization has a capstone; every required tool has an access alternative or is explicitly resource-gated; links and published lesson assets exist; status is honest.

**Update policy:** Changes to a prerequisite must trigger review of descendant modules, not silently strand active learners. Maintain redirect maps for retired IDs and document migrations.

## 19. Data flow diagrams (DFD): curriculum, learning and assessment

**Authored DFD tutorial series (complete written sequence):** [DFD01: Level 1 fundamentals](tutorials/DFD01.md) → [DFD02: Level 2 learner assessment and recovery](tutorials/DFD02.md) → [DFD03: balancing, errors and dictionaries](tutorials/DFD03.md) → [DFD04: practical diagrams.net drawing](tutorials/DFD04.md) → [DFD05: practical Mermaid Markdown](tutorials/DFD05.md). All five are standalone Markdown lessons with worked diagrams, text descriptions, practical assignments and assessment rubrics. **Novice classroom validation remains outstanding.**

**Production tracker:** [TODO.md](TODO.md) · **Lesson standard:** [TUTORIAL_TEMPLATE.md](TUTORIAL_TEMPLATE.md).

**Why both diagrams and arrows?** The prerequisite graph shows **learning order**; a **data-flow diagram** shows **which information moves** between people, lessons, practice tools, progress records, tutor feedback and published curriculum. DFD processes are numbered; named data stores keep different categories of evidence separate.

### DFD Level 0: Overall learning service

~~~mermaid
flowchart LR
    L["External: Learner"]
    R["External: Tutor / Assessor"]
    A["External: Curriculum Author / Reviewer"]
    X["External: Software / Offline Practice Context"]
    P0(("P0: Zero-to-specialist learning service"))
    L -->|"Goals, existing skills, tool practice, project submissions"| P0
    P0 -->|"Lessons, accessible alternatives, feedback, progress, next step"| L
    R -->|"Coaching, assessment, accommodations where applicable"| P0
    P0 -->|"Submissions for review, learner support needs"| R
    A -->|"New modules, tool guides, prerequisite changes"| P0
    P0 -->|"Validation results and review requests"| A
    P0 -->|"Safe practice exercises / setup data"| X
    X -->|"Practice artifacts, outputs and errors"| P0
~~~

### DFD Level 1: Step-by-step information flows

~~~mermaid
flowchart TB
    Learner["External: Learner"]
    Tutor["External: Tutor / Assessor"]
    Author["External: Curriculum Author / Reviewer"]
    Tool["External: Software / Lab"]

    P1(("1. Diagnose entry capability and access"))
    P2(("2. Validate prerequisites and route"))
    P3(("3. Deliver concept + one-tool lesson + human skill"))
    P4(("4. Practise, collaborate and submit evidence"))
    P5(("5. Assess, coach and remediate"))
    P6(("6. Review content and verify dependencies"))
    P7(("7. Build portfolio and issue accurate completion record"))

    D1[("D1: Module and prerequisite registry")]
    D2[("D2: Reviewed lessons + software guides")]
    D3[("D3: Learner progress and evidence")]
    D4[("D4: Rubrics + assessment decisions")]
    D5[("D5: Portfolio artifacts and completion records")]

    Learner -->|"Goals, entry demonstration, access preferences"| P1
    P1 -->|"Documented entry evidence"| D3
    D3 -->|"Demonstrated competencies"| P2
    D1 -->|"Prerequisites, tracks, gates and alternatives"| P2
    P2 -->|"Proposed next approved lesson"| P3
    D2 -->|"Concept lesson, tool tutorial, practice assets"| P3
    P3 -->|"Accessible instructions, practice tasks"| Learner
    P3 -->|"Lab inputs and safe task instructions"| Tool
    Learner -->|"Individual and team submissions"| P4
    Tool -->|"Outputs, files and execution errors"| P4
    P4 -->|"Learner artifact + explanation + collaboration evidence"| P5
    D4 -->|"Skill-specific rubrics"| P5
    Tutor -->|"Feedback, observed evidence, reasonable adjustments"| P5
    P5 -->|"Assessment and recommended recovery"| Learner
    P5 -->|"Demonstrated/needs practice outcomes"| D3
    P5 -->|"Assessment rationale"| D4
    D3 -->|"Verified mastery + completed gates"| P7
    P4 -->|"Approved project artifacts"| P7
    P7 -->|"Portfolio + truthful completion summary"| Learner
    P7 -->|"Reviewed portfolio and completion evidence"| D5
    Author -->|"Drafts, new prerequisites, tool updates"| P6
    D1 -->|"Current graph and references"| P6
    D2 -->|"Existing lessons for QA"| P6
    D4 -->|"Anonymized confusion/error patterns where appropriate"| P6
    P6 -->|"Validated node IDs + edges"| D1
    P6 -->|"Reviewed lessons and tool guides"| D2
    P6 -->|"Review findings and required fixes"| Author
~~~

### DFD Level 2: Struggling learner, soft-skill practice and mastery loop

~~~mermaid
flowchart LR
    L["Learner"]
    T["Tutor / Peer, with appropriate consent"]
    D3[("D3: Learner progress")]
    D4[("D4: Skill rubrics and evidence")]
    D2[("D2: Prerequisite and recovery lessons")]
    P51(("5.1 Observe a real task"))
    P52(("5.2 Compare with clear rubric"))
    P53{"5.3 Evidence demonstrates target skill?"}
    P54(("5.4 Select missing prerequisite"))
    P55(("5.5 Coach and practise an accessible alternative"))
    P56(("5.6 Record demonstrated competency"))
    P57(("5.7 Suggest next eligible node"))

    L -->|"Practice, explanation, collaboration evidence"| P51
    T -->|"Observation and constructive feedback"| P51
    P51 -->|"Observed behaviours and artifacts"| P52
    D4 -->|"Rubric with observable criteria"| P52
    P52 -->|"Evidence-backed judgement"| P53
    P53 -->|"No / needs more practice"| P54
    D3 -->|"Attempts and prior mastery"| P54
    D2 -->|"Recovery lesson options"| P54
    P54 -->|"Selected recovery activity"| P55
    T -->|"Supported demonstration"| P55
    P55 -->|"Guided task + accessible practice"| L
    L -->|"Reattempt with different example"| P51
    P53 -->|"Yes, criterion demonstrated"| P56
    P56 -->|"Evidence and skill result"| D3
    P56 -->|"Decision and assessor note"| D4
    P56 -->|"Verified completed skill"| P57
    P57 -->|"Next lesson recommendation"| L
~~~



## 20. Reverse-order WEB tool lab authoring update (2026-10-20)

An earlier **reverse-order authoring batch** processed the bottom of [TODO.md](TODO.md) upward. The current requested work continues **top-to-bottom** from Research Methods. The following are written Markdown lessons, **not externally validated runtime exercises**:

- [WEB-T13: Deploy a Static Website to Vercel Safely](tutorials/WEB-T13.md)
- [WEB-T12: Test an HTTP API with curl](tutorials/WEB-T12.md)
- [WEB-T11: Create and Query a Local PostgreSQL Practice Database](tutorials/WEB-T11.md)
- [WEB-T10: Build and Validate a Simple PHP Form](tutorials/WEB-T10.md)
- [WEB-T09: Start a Small Flask JSON Service](tutorials/WEB-T09.md)
- [WEB-T08: Style a Responsive Page with Tailwind CSS](tutorials/WEB-T08.md)
- [WEB-T07: Create an Interactive React Task List](tutorials/WEB-T07.md)
- [WEB-T06: Run and Build a Vanilla JavaScript Site with Vite](tutorials/WEB-T06.md)
- [WEB-T05: Use Node.js and npm for a Reproducible Mini-project](tutorials/WEB-T05.md)
- [WEB-T04: Create a GitHub Repository, Branch and Pull Request](tutorials/WEB-T04.md)

**Next writing targets:** WEB-T03 → WEB-T02 → WEB-T01 → WEB-C → WEB06 → WEB01, then the next outstanding track upward. The learner's prerequisite sequence is **not reversed**: [Z01](tutorials/Z01.md) and other foundation modules precede beginner web concepts; tool labs are scheduled only after their prerequisites are demonstrated. Tool version and novice classroom review remain open.


## 20. Authored research, software engineering and security batch (2026-10-20)



### Research, software engineering and cybersecurity: 25 authored lessons (2026-10-20)

**Research methods (7):** [RES02](tutorials/RES02.md) · [RES03](tutorials/RES03.md) · [RES04](tutorials/RES04.md) · [RES05](tutorials/RES05.md) · [RES-C](tutorials/RES-C.md) · [RES-T01](tutorials/RES-T01.md) · [RES-T02](tutorials/RES-T02.md).

**Software engineering (12):** [SDE01](tutorials/SDE01.md) · [SDE02](tutorials/SDE02.md) · [SDE03](tutorials/SDE03.md) · [SDE04](tutorials/SDE04.md) · [SDE05](tutorials/SDE05.md) · [SDE06](tutorials/SDE06.md) · [SDE-C](tutorials/SDE-C.md) · [SDE-T01](tutorials/SDE-T01.md) · [SDE-T02](tutorials/SDE-T02.md) · [SDE-T03](tutorials/SDE-T03.md) · [SDE-T04](tutorials/SDE-T04.md) · [SDE-T05](tutorials/SDE-T05.md).

**Cybersecurity fundamentals (6):** [SEC01](tutorials/SEC01.md) · [SEC02](tutorials/SEC02.md) · [SEC03](tutorials/SEC03.md) · [SEC04](tutorials/SEC04.md) · [SEC05](tutorials/SEC05.md) · [SEC-C](tutorials/SEC-C.md).

These files contain real exercises, numeric/code examples, accessible Mermaid diagrams, independent assessment and worked checking guides. They are **written tutorials**, not evidence of successful tool operation, ethical approval or novice mastery. Next: SEC-T01–SEC-T04; then Technical Writing (TWR).


**Historical inventory snapshot:** 369 tutorial Markdown files including the concurrent WEB-T04–WEB-T13 authoring batch at that earlier point. Later commits added [SEC-T01–SEC-T04](tutorials/SEC-T01.md) and [WEB-T01–WEB-T03](tutorials/WEB-T01.md), as well as the remaining WEB core lessons. Independent learner, tool-version, security and accessibility review remain release gates.


## 21. Web Development lesson authorship completed in reverse queue (2026-10-20)

The next ten written modules have been added:
- [WEB-T03: Git Locally: Save, Compare and Recover File Versions](tutorials/WEB-T03.md)
- [WEB-T02: Browser Developer Tools: Inspect, Test and Debug](tutorials/WEB-T02.md)
- [WEB-T01: Visual Studio Code: Create, Save and Open Your First Page](tutorials/WEB-T01.md)
- [WEB-C: Web Capstone: Accessible Training-Enquiry Demo](tutorials/WEB-C.md)
- [WEB06: Git, Tests, Release Decisions and Web Maintenance](tutorials/WEB06.md)
- [WEB05: Understand Web Backends, HTTP, Databases and Access](tutorials/WEB05.md)
- [WEB04: Forms and Browser Validation with JavaScript](tutorials/WEB04.md)
- [WEB03: JavaScript Basics: Variables, Events and a Counter](tutorials/WEB03.md)
- [WEB02: CSS: Create a Responsive and Accessible Layout](tutorials/WEB02.md)
- [WEB01: HTML: Build Your First Meaningful Web Page](tutorials/WEB01.md)

**Authoring order** (bottom-to-top checklist): WEB-T03 → WEB-T02 → WEB-T01 → WEB-C → WEB06 → WEB05 → WEB04 → WEB03 → WEB02 → WEB01. **Learner order remains forward**, following the [WEB01](tutorials/WEB01.md) to [WEB-C](tutorials/WEB-C.md) prerequisites. Every newly authored lesson contains one Mermaid diagram with text alternative, guided and independent tasks, answer key, safety caveats, and a 30-point rubric. The next authoring queue is TWR-T03 through TWR01. Live tool versions and novice classroom tests remain unverified.


**Repository inventory correction (2026-10-20):** The actual tree now contains **379 authored tutorial Markdown files**, including WEB01–WEB06, WEB-C and all WEB-T01–WEB-T13 labs. Counts from earlier dated release notes represent snapshots, not today's current total. Device-specific execution and novice classroom validation have not been completed by this commit.


## 23. October 20 top-to-bottom content continuation



### Top-to-bottom continuation: 27 new Markdown lessons (2026-10-20)

- **Cybersecurity practical labs (4):** [SEC-T01](tutorials/SEC-T01.md) · [SEC-T02](tutorials/SEC-T02.md) · [SEC-T03](tutorials/SEC-T03.md) · [SEC-T04](tutorials/SEC-T04.md).
- **Technical writing, capstone and software tools (9):** [TWR01](tutorials/TWR01.md) · [TWR02](tutorials/TWR02.md) · [TWR03](tutorials/TWR03.md) · [TWR04](tutorials/TWR04.md) · [TWR05](tutorials/TWR05.md) · [TWR-C](tutorials/TWR-C.md) · [TWR-T01](tutorials/TWR-T01.md) · [TWR-T02](tutorials/TWR-T02.md) · [TWR-T03](tutorials/TWR-T03.md).
- **Health informatics and synthetic EHR (6):** [HLT01](tutorials/HLT01.md) · [HLT02](tutorials/HLT02.md) · [HLT03](tutorials/HLT03.md) · [HLT04](tutorials/HLT04.md) · [HLT05](tutorials/HLT05.md) · [HLT-C](tutorials/HLT-C.md).
- **Computer hardware, support and safety (8):** [HWS01](tutorials/HWS01.md) · [HWS02](tutorials/HWS02.md) · [HWS03](tutorials/HWS03.md) · [HWS04](tutorials/HWS04.md) · [HWS05](tutorials/HWS05.md) · [HWS06](tutorials/HWS06.md) · [HWS07](tutorials/HWS07.md) · [HWS-C](tutorials/HWS-C.md).

**Current repository inventory:** 406 actual `.md` tutorial files under `tutorials/`. These are authored learning resources, not evidence of a classroom novice study, medical-device validation, security scan, professional hardware repair or named application acceptance test. **Next top-down content strand:** IOT01–IOT05 and IOT-C (low-voltage/simulation only), followed by additional missing specialization labs and teaching-quality review.


**Evidence policy:** Authored Markdown does not mean a learner demonstration or clinical/security/hardware service action was actually performed. Check each prerequisite for real learner mastery before using tools.


## 23. Soft-skills tool lab writing in reverse order (2026-10-20)

- [SFT-T12: OBS Studio: Record an Accessible Teaching Demonstration](tutorials/SFT-T12.md)
- [SFT-T11: Google Calendar: Plan a Realistic Week Without Overbooking](tutorials/SFT-T11.md)
- [SFT-T10: Shared Decision Log: Record Who Decided What and Why](tutorials/SFT-T10.md)
- [SFT-T09: Practice Customer Support: Triage a Fictional Inbox](tutorials/SFT-T09.md)
- [SFT-T08: Canva: Draw a Clear Team Communication Process](tutorials/SFT-T08.md)

These are authored Markdown tutorials; the actual software and beginner tests have not been performed. Learners must follow [SFT core progression](tutorials/SFT01.md) and module prerequisites, **not** the reversed content-authoring order. Next authoring SFT-T07 through SFT-T01.


## 24. Soft-skills lab authoring (SFT-T07 through SFT-T03)

- [SFT-T07: LibreOffice Calc: Track an Honest Team Budget](tutorials/SFT-T07.md)
- [SFT-T06: LibreOffice Impress: Make a Clear Three-Slide Briefing](tutorials/SFT-T06.md)
- [SFT-T05: Trello: Run a Small Team Task Board](tutorials/SFT-T05.md)
- [SFT-T04: Google Meet: Organize a Respectful Online Team Meeting](tutorials/SFT-T04.md)
- [SFT-T03: Google Docs: Give and Respond to Constructive Comments](tutorials/SFT-T03.md)

**Content status:** Authored, unverified software execution and novice testing. **Next writing targets:** SFT-T02 and SFT-T01, then earlier unfinished software lessons. Actual learner progression follows each module's prerequisites, not the backwards writing queue.


## 24. Authored IoT, Mathematics, Accessibility, Agriculture and AI practice


### 2026-10-20: Top-to-bottom course continuation, 25 new lessons

This release completes written **IoT** and **Applied Mathematics** core/capstone paths, all four **ACC** accessibility tool labs, all three **AGR** agricultural tool labs, and the first six **AIA** one-tool AI literacy labs. Work was authored from the earliest incomplete core track downward through subsequent practical strands.

- **IoT, 6 lessons:** [IOT01](tutorials/IOT01.md) · [IOT02](tutorials/IOT02.md) · [IOT03](tutorials/IOT03.md) · [IOT04](tutorials/IOT04.md) · [IOT05](tutorials/IOT05.md) · [IOT-C](tutorials/IOT-C.md).
- **Applied Mathematics, 6 lessons:** [MAT01](tutorials/MAT01.md) · [MAT02](tutorials/MAT02.md) · [MAT03](tutorials/MAT03.md) · [MAT04](tutorials/MAT04.md) · [MAT05](tutorials/MAT05.md) · [MAT-C](tutorials/MAT-C.md).
- **Accessibility practice, 4 lessons:** [ACC-T01](tutorials/ACC-T01.md) · [ACC-T02](tutorials/ACC-T02.md) · [ACC-T03](tutorials/ACC-T03.md) · [ACC-T04](tutorials/ACC-T04.md).
- **Agricultural Technology practice, 3 lessons:** [AGR-T01](tutorials/AGR-T01.md) · [AGR-T02](tutorials/AGR-T02.md) · [AGR-T03](tutorials/AGR-T03.md).
- **Applied AI user literacy, 6 lessons:** [AIA-T01](tutorials/AIA-T01.md) · [AIA-T02](tutorials/AIA-T02.md) · [AIA-T03](tutorials/AIA-T03.md) · [AIA-T04](tutorials/AIA-T04.md) · [AIA-T05](tutorials/AIA-T05.md) · [AIA-T06](tutorials/AIA-T06.md).

**Actual lesson-file inventory at this commit:** 441 standalone Markdown tutorial files in `tutorials/`, excluding README, graph, template and TODO. Older inventory numbers in historical release notes are snapshots, not current totals.

**Content-review status:** Authored Markdown with guided exercises, diagrams and text alternatives, answer keys, independent changed-data problems, troubleshooting and marking rubrics. **Not independently novice tested, certified for hardware/health use, or execution-verified in all named products.**

**Next top-down content gap:** AIA-T07 through AIA-T24 (each one tool per lesson), followed by remaining specialty practical labs; separately, complete beginner-pilot and link/dependency validation.


**Prerequisite reminder:** IoT low-voltage instruction must never be used to justify mains wiring. AI output and automated accessibility results need human checking. Mathematical examples use synthetic figures; learner assessment and real-world deployment require separate evidence.


## Reverse-order writing update: soft skills and mathematics tools (20 October 2026)

- [SFT-T02: Gmail: Write, Review and Safely Save a Professional Email Draft](tutorials/SFT-T02.md)
- [SFT-T01: Notes and Text Editors: Capture Decisions and Action Items](tutorials/SFT-T01.md)
- [MAT-T03: Jupyter and NumPy: Calculate and Verify a Numerical Model](tutorials/MAT-T03.md)
- [MAT-T02: Desmos: Explore Linear Functions and Graph Interpretation](tutorials/MAT-T02.md)
- [MAT-T01: GeoGebra: Construct and Check Geometry with a Dynamic Diagram](tutorials/MAT-T01.md)

These are authored learning assets with actual trial/learner validation pending; learner prerequisites remain forward-directed even as the authoring queue proceeds backwards. Next targets: IOT-T03 through IOT-T01, then ICT-T20 down.


## Reverse-order IoT practice authored (2026-10-20)
- [IOT-T03: ESP32 in Wokwi: Simulate an LED Status Indicator](tutorials/IOT-T03.md)
- [IOT-T02: Arduino IDE: Verify a Blink Sketch and Read Compiler Feedback](tutorials/IOT-T02.md)
- [IOT-T01: Wokwi: Simulate an Arduino LED and Resistor Circuit](tutorials/IOT-T01.md)

Virtual/low-voltage teaching only; no mains wiring. Actual simulator/tool and novice testing remain pending. Writing queue continues at ICT-T20.


## Reverse-order ICT writing update (2026-10-20)
- [ICT-T20: Android Camera and Gallery: Capture, Crop and Protect a Practice Photo](tutorials/ICT-T20.md)
- [ICT-T19: Device Storage and Backup: Copy, Restore and Verify Practice Files](tutorials/ICT-T19.md)

Written lessons, not real Android/Windows device test evidence. Next writing target: ICT-T18; students still follow prerequisites in normal order.


## 25. Applied AI and MLOps tool authoring continuation


### Top-to-bottom authoring release: 25 AI and blockchain labs (2026-10-20)

**Applied AI tools (18):** [AIA-T07](tutorials/AIA-T07.md) · [AIA-T08](tutorials/AIA-T08.md) · [AIA-T09](tutorials/AIA-T09.md) · [AIA-T10](tutorials/AIA-T10.md) · [AIA-T11](tutorials/AIA-T11.md) · [AIA-T12](tutorials/AIA-T12.md) · [AIA-T13](tutorials/AIA-T13.md) · [AIA-T14](tutorials/AIA-T14.md) · [AIA-T15](tutorials/AIA-T15.md) · [AIA-T16](tutorials/AIA-T16.md) · [AIA-T17](tutorials/AIA-T17.md) · [AIA-T18](tutorials/AIA-T18.md) · [AIA-T19](tutorials/AIA-T19.md) · [AIA-T20](tutorials/AIA-T20.md) · [AIA-T21](tutorials/AIA-T21.md) · [AIA-T22](tutorials/AIA-T22.md) · [AIA-T23](tutorials/AIA-T23.md) · [AIA-T24](tutorials/AIA-T24.md).

**AI Research / MLOps tools (6):** [AIR-T01](tutorials/AIR-T01.md) · [AIR-T02](tutorials/AIR-T02.md) · [AIR-T03](tutorials/AIR-T03.md) · [AIR-T04](tutorials/AIR-T04.md) · [AIR-T05](tutorials/AIR-T05.md) · [AIR-T06](tutorials/AIR-T06.md).

**Blockchain (1):** [BLC-T01](tutorials/BLC-T01.md).

**Verified current written inventory: 476 standalone Markdown tutorial files** in `tutorials/`. All 25 named lessons exist and are marked authored in TODO. Software operation, current vendor-version compatibility, classroom novice review, accessibility pilots, model training and security assessment remain separate, incomplete quality gates.

**Next top-to-bottom batch:** BLC-T02, BUS-T01–T04, CAR-T01–T03 and CSC practice labs, after checking the repository for other parallel commits.

These are written teaching materials. Tool execution and deployment claims are explicitly outside the scope of this release.


### Reverse-order ICT practicals ICT-T18–ICT-T14 (20 October 2026)

- [ICT-T18: Password Managers and Multifactor Authentication: Protect a Practice Account](tutorials/ICT-T18.md)
- [ICT-T17: Google Calendar: Create Events, Reminders and a Conflict-Free Practice Week](tutorials/ICT-T17.md)
- [ICT-T16: Video Meetings: Join Safely, Use Captions and Record Accurate Notes](tutorials/ICT-T16.md)
- [ICT-T15: PDF Viewer and Print-to-PDF: Create, Open and Check a Document](tutorials/ICT-T15.md)
- [ICT-T14: Google Forms: Create a Privacy-Safe Practice Quiz and Review Responses](tutorials/ICT-T14.md)

Learner progression continues forward from core skills; reverse order applies only to writing. Vendor UI verification and novice testing are not yet completed. Next target: ICT-T13.


### ICT reverse-order authoring: ICT-T13 through ICT-T09 (20 October 2026)

- [ICT-T13: LibreOffice Impress: Build, Rehearse and Export an Accessible Presentation](tutorials/ICT-T13.md)
- [ICT-T12: Google Slides: Create and Share a Four-Slide Teaching Deck Safely](tutorials/ICT-T12.md)
- [ICT-T11: LibreOffice Calc: Make and Verify a Mini-Shop Sales Sheet](tutorials/ICT-T11.md)
- [ICT-T10: Google Sheets: Enter Data, Calculate Totals and Share Read-Only](tutorials/ICT-T10.md)
- [ICT-T09: LibreOffice Writer: Create a Structured Two-Page Practice Report](tutorials/ICT-T09.md)

Learners still progress from prerequisite skills upward in normal order. Written course modules do not constitute actual validated tool proficiency. Next authoring ICT-T08 through ICT-T04.


## 26. Business, career, algorithms, data and DevOps software labs



### Top-to-bottom applied software curriculum batch · 25 tutorials · 20 October 2026

**Blockchain practice (1):** [BLC-T02](tutorials/BLC-T02.md).

**Business tools (4):** [BUS-T01](tutorials/BUS-T01.md) · [BUS-T02](tutorials/BUS-T02.md) · [BUS-T03](tutorials/BUS-T03.md) · [BUS-T04](tutorials/BUS-T04.md).

**Career tools (3):** [CAR-T01](tutorials/CAR-T01.md) · [CAR-T02](tutorials/CAR-T02.md) · [CAR-T03](tutorials/CAR-T03.md).

**Computer science tools (5):** [CSC-T01](tutorials/CSC-T01.md) · [CSC-T02](tutorials/CSC-T02.md) · [CSC-T03](tutorials/CSC-T03.md) · [CSC-T04](tutorials/CSC-T04.md) · [CSC-T05](tutorials/CSC-T05.md).

**Data analysis tools (6):** [DAN-T01](tutorials/DAN-T01.md) · [DAN-T02](tutorials/DAN-T02.md) · [DAN-T03](tutorials/DAN-T03.md) · [DAN-T04](tutorials/DAN-T04.md) · [DAN-T05](tutorials/DAN-T05.md) · [DAN-T06](tutorials/DAN-T06.md).

**Database engineering tools (4):** [DBE-T01](tutorials/DBE-T01.md) · [DBE-T02](tutorials/DBE-T02.md) · [DBE-T03](tutorials/DBE-T03.md) · [DBE-T04](tutorials/DBE-T04.md).

**DevOps tools (2):** [DEV-T01](tutorials/DEV-T01.md) · [DEV-T02](tutorials/DEV-T02.md).

**Actual Markdown tutorial inventory: 511 files in `tutorials/`** at this index update, including the concurrently authored ICT-T09–ICT-T18 material retained from the existing branch. All 25 new paths exist and all 25 corresponding TODO boxes are now checked.

**Authored does not mean tested.** These are standalone teaching manuscripts, with expected outputs, guided and independent practicals, troubleshooting, text-accessible Mermaid diagrams and scoring rubrics. The authoring pass did not run Hardhat, Docker, CI, spreadsheet cloud accounts, Power BI, Looker Studio, external databases, Apache Airflow, or live classroom pilot; vendor-version checks remain pending.

**Next top-down checklist gap:** DEV-T03 (Vercel/other supported deployment) through DEV-T05 (monitoring and error logging), followed by the remaining data science and specialty software labs. Update actual status only after reviewing current repository state.


This batch is deliberately based on synthetic practice data; no real bank payment, smart-contract transfer, employment application, student record or production deployment was performed.


### ICT-T08→ICT-T04 authored (20 October 2026)

- [ICT-T08: Google Docs: Write, Review and Share a Beginner-Friendly Notice](tutorials/ICT-T08.md)
- [ICT-T07: Google Drive: Organize, Find and Restrict Access to Practice Files](tutorials/ICT-T07.md)
- [ICT-T06: Gmail: Compose, Attach and Review a Safe Practice Draft](tutorials/ICT-T06.md)
- [ICT-T05: Chrome or Firefox: Use Tabs, Addresses and Reliable Search](tutorials/ICT-T05.md)
- [ICT-T04: Android Keyboard and Windows Notepad: Type, Correct and Save Practice Text](tutorials/ICT-T04.md)

Reverse order is **content creation order**, not the learner route. Each lesson links to earlier foundational prerequisites. Real Google Docs/Drive/Gmail and device operation, classroom validation, and accessibility checks are separate pending gates. The next writing gap begins with ICT-T03.


## 27. Top-down tool route and six-part Android mini-curriculum


### Applied tutorials authoring release: 25 lessons · 20 October 2026

**DevOps (3):** [DEV-T03](tutorials/DEV-T03.md) · [DEV-T04](tutorials/DEV-T04.md) · [DEV-T05](tutorials/DEV-T05.md).

**Data Science (5):** [DSC-T01](tutorials/DSC-T01.md) · [DSC-T02](tutorials/DSC-T02.md) · [DSC-T03](tutorials/DSC-T03.md) · [DSC-T04](tutorials/DSC-T04.md) · [DSC-T05](tutorials/DSC-T05.md).

**Health Informatics (2):** [HLT-T01](tutorials/HLT-T01.md) · [HLT-T02](tutorials/HLT-T02.md).

**Windows hardware support (6):** [HWS-T01](tutorials/HWS-T01.md) · [HWS-T02](tutorials/HWS-T02.md) · [HWS-T03](tutorials/HWS-T03.md) · [HWS-T04](tutorials/HWS-T04.md) · [HWS-T05](tutorials/HWS-T05.md) · [HWS-T06](tutorials/HWS-T06.md).

**Foundational ICT (3):** [ICT-T01](tutorials/ICT-T01.md) · [ICT-T02](tutorials/ICT-T02.md) · [ICT-T03](tutorials/ICT-T03.md).

**Fine-grained Android skills (6):** [ICT-T01.1](tutorials/ICT-T01.1.md) · [ICT-T01.2](tutorials/ICT-T01.2.md) · [ICT-T01.3](tutorials/ICT-T01.3.md) · [ICT-T01.4](tutorials/ICT-T01.4.md) · [ICT-T01.5](tutorials/ICT-T01.5.md) · [ICT-T01.6](tutorials/ICT-T01.6.md).

**Verified authored lesson inventory: 541 Markdown tutorials** counted from the live `tutorials/` tree. **25** new lesson files authored in this continuation; 5 parallel ICT-T04–T08 lessons were previously authored and left untouched.

**Distinguish manuscript from validation:** Each lesson includes learner-facing steps, safe fictional examples, expected and changed-input results, text-accessible diagrams, 30-point assessment and an explicit NOT RUN status for live tool and first-time learner testing. Tool tests, platform deployments, Windows operations and FHIR compliance are *not* certified here.

**Next quality gate:** Link-check all tutorial references; test key code snippets and source documentation against actual software versions; pilot the zero-to-ICT sequence with a true novice and track corrections in separate QA records.

### Expanded ICT-T01 six-gate route

| Gate | Practical action | Required demonstration |
| --- | --- | --- |
| [ICT-T01.1](tutorials/ICT-T01.1.md) | Home/app drawer/status bar | Recognize screen regions and return Home |
| [ICT-T01.2](tutorials/ICT-T01.2.md) | Back, Home and Recents | Correctly move among practice screens |
| [ICT-T01.3](tutorials/ICT-T01.3.md) | Inspect Quick Settings without toggles | Zero settings changed while observing |
| [ICT-T01.4](tutorials/ICT-T01.4.md) | Restore display comfort | Brightness restored with consent |
| [ICT-T01.5](tutorials/ICT-T01.5.md) | Read fake notifications privately | No actual private alerts read or copied |
| [ICT-T01.6](tutorials/ICT-T01.6.md) | Complete the independent navigation gate | Four core actions independently observed |

**Practical test rule:** A printed/simulated exercise earns concept-credit only. Real device-proficiency requires an observed consented demonstration that preserves user settings and private information.


### Complete ICT practical set and tool index reconciliation (20 October 2026)



ICT-T01–ICT-T20 now exist in the written curriculum. 0 pre-existing tool modules were recognized in the authoring checklist. Learner order still follows foundation prerequisites, not the reverse writing queue. Real hands-on results and first-time learner validation remain NOT RUN.


### Android zero-to-device micro-sequence (2026-10-20)

[ICT-T01](tutorials/ICT-T01.md) → [ICT-T01.1](tutorials/ICT-T01.1.md) → [ICT-T01.2](tutorials/ICT-T01.2.md) → [ICT-T01.3](tutorials/ICT-T01.3.md) → [ICT-T01.4](tutorials/ICT-T01.4.md) → [ICT-T01.5](tutorials/ICT-T01.5.md) → [ICT-T01.6](tutorials/ICT-T01.6.md) → [ICT-T02](tutorials/ICT-T02.md).

These six micro-lessons are authored companion modules, not completed live learner trials.

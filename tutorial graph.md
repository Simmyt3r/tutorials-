# Tutorial Graph: From Zero to Specialization

**Version:** 0.1 (living curriculum blueprint)  
**Updated:** 2026-10-16  
**Audience:** Complete beginners, including learners with little or no prior computer experience  
**Status:** Planning. Modules listed here are **not** published lessons until their individual tutorial files exist and pass review.

> **North star:** Take a learner from "I do not know how to use this" to "I understand the wider digital world, can choose a direction, and can independently build something useful in that field."

## 1. How to read and maintain this graph

This is a **learning dependency graph**, not a fixed classroom timetable. Every learner first builds digital confidence, completes a shared general foundation, and samples several fields before choosing a specialization.

- **Node** = one small learning module with a concrete outcome.
- **Arrow (A → B)** = learn A before B.
- **Gate** = a practical demonstration of readiness, not just a quiz score.
- **Bridge** = a short prerequisite module that lets someone change fields without restarting.
- **Capstone** = a real-world project completed mostly independently.
- **Status** = planned, drafting, review, published, or needs-update. All nodes in v0.1 are **planned**.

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

### DAN: Data analysis and business intelligence

- **DAN01:** Good questions, data collection, quality and ethics.
- **DAN02:** Spreadsheet formulas, cleaning, filtering and pivots.
- **DAN03:** Charts, storytelling and dashboards.
- **DAN04:** Descriptive statistics, sampling and misleading comparisons.
- **DAN05:** SQL basics and relational data.
- **DAN06:** Reproducible reporting and business recommendations.
- **DAN-C:** Capstone: produce a documented analysis with actionable findings.

**Chain:** E03 + F04 → DAN01 → DAN02 → DAN03 → DAN04 → DAN05 → DAN06 → DAN-C.

### DSC: Data science

- **DSC01:** Python notebooks and reproducible environments.
- **DSC02:** Data manipulation with tables/dataframes and missing values.
- **DSC03:** Probability, distributions, sampling and statistical inference.
- **DSC04:** Exploratory analysis, visualizations and hypotheses.
- **DSC05:** Experiments, causality cautions, validation and reporting.
- **DSC-C:** Capstone: complete a reproducible investigation using an openly usable dataset.

**Chain:** DAN02 + DAN04 + SDE02 → DSC01 → DSC02 → DSC03 → DSC04 → DSC05 → DSC-C.

### MLE: Machine learning

- **MLE01:** Learning from examples, labels and basic algorithms.
- **MLE02:** Train/validation/test splits, leakage, baselines and metrics.
- **MLE03:** Features, preprocessing and pipelines.
- **MLE04:** Supervised and unsupervised approaches and error analysis.
- **MLE05:** Responsible deployment, monitoring and model drift.
- **MLE-C:** Capstone: compare a baseline and model with a documented evaluation.

**Chain:** DSC02 + DSC03 → MLE01 → MLE02 → MLE03 → MLE04 → MLE05 → MLE-C.

### AIA: Applied AI, generative AI and AI systems

- **AIA01:** What AI can and cannot do; rule systems vs trained models.
- **AIA02:** Prompts, structured tasks, grounding and human review.
- **AIA03:** Data privacy, hallucinations, bias, copyright and safe use.
- **AIA04:** AI APIs/local models, retrieval and basic integration (**requires SDE02**).
- **AIA05:** Evaluation, failure cases, cost, security and monitoring.
- **AIA-C:** Capstone: an AI-assisted tool with test cases, limitations and human fallback.

**Chain:** E05 + F10 → AIA01 → AIA02 → AIA03; SDE02 + AIA03 → AIA04 → AIA05 → AIA-C. Learners may finish a **non-coding AI literacy route** at AIA03 without needing SDE02.

### GRA: Graphic design and visual communication

- **GRA01:** Composition, hierarchy, contrast and spacing.
- **GRA02:** Typography, colour and accessible legibility.
- **GRA03:** Raster vs vector graphics, image size and file formats.
- **GRA04:** Practical tools, editing, layouts and reusable templates.
- **GRA05:** Identity systems, branding, feedback and export for print/screens.
- **GRA-C:** Capstone: produce a consistent identity pack and three real-use designs.

**Chain:** E04 + F08 → GRA01 → GRA02 → GRA03 → GRA04 → GRA05 → GRA-C.

### UX: User experience and interface design

- **UX01:** User needs, interviews and observation.
- **UX02:** User journeys, task flows and information architecture.
- **UX03:** Wireframes, prototypes and design systems.
- **UX04:** Accessibility, mobile usability and readable content.
- **UX05:** Usability tests, findings and iteration.
- **UX-C:** Capstone: redesign a problematic workflow and test a prototype.

**Chain:** (E04 or E09) + F09 → UX01 → UX02 → UX03 → UX04 → UX05 → UX-C.

### BUS: Business development and entrepreneurship

- **BUS01:** Discover and validate a real customer problem.
- **BUS02:** Market, alternatives, customers and competitor research.
- **BUS03:** Value proposition, business model and simple economics.
- **BUS04:** Pricing, cash flow, records, risk and relevant compliance basics.
- **BUS05:** Sales conversations, negotiation, service and ethical growth.
- **BUS06:** Pilot, measure outcomes, learn and adapt.
- **BUS-C:** Capstone: run a small evidence-based business validation pilot.

**Chain:** E06 + F11 → BUS01 → BUS02 → BUS03 → BUS04 → BUS05 → BUS06 → BUS-C.

### MKT: Digital marketing and sales

- **MKT01:** Audience, positioning and clear messages.
- **MKT02:** Content planning, storytelling and visual assets.
- **MKT03:** Website discovery, search basics and social distribution.
- **MKT04:** Reach, conversion, attribution and respectful analytics.
- **MKT05:** Campaign tests, budgeting, reporting and improvement.
- **MKT-C:** Capstone: run or simulate a measurable marketing campaign.

**Chain:** (E06 or E11) + F09 → MKT01 → MKT02 → MKT03 → MKT04 → MKT05 → MKT-C.

### PM: Product and project management

- **PM01:** Product goals, users and problem definition.
- **PM02:** Scope, requirements, prioritization and trade-offs.
- **PM03:** Milestones, roles, team communication and risk.
- **PM04:** Feedback, quality, experiments and progress reporting.
- **PM05:** Release planning, documentation and continuous improvement.
- **PM-C:** Capstone: plan and coordinate a small demonstrable product delivery.

**Chain:** E06 + F09 → PM01 → PM02 → PM03 → PM04 → PM05 → PM-C.

### SEC: Cybersecurity and digital defence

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

### GEO: GIS, satellite imagery and geospatial analysis

- **GEO01:** Maps, scale, coordinates, layers and projections.
- **GEO02:** Collecting location data and assessing accuracy.
- **GEO03:** GIS software, vector/raster data and map layouts.
- **GEO04:** Spatial queries, buffers, area and distance calculations.
- **GEO05:** Remote sensing basics, imagery dates, clouds and interpretation.
- **GEO06:** Map storytelling, uncertainty, consent and spatial ethics.
- **GEO-C:** Capstone: answer a local planning, environment or service question with a map and reproducible method.

**Chain:** E10 + F04 → GEO01 → GEO02 → GEO03 → GEO04 → GEO05 → GEO06 → GEO-C.

### MED: Digital media, video and audio production

- **MED01:** Audience, story and storyboard.
- **MED02:** Basic shooting, audio, lighting and consent.
- **MED03:** Editing clips, images, audio and transitions.
- **MED04:** Captions, accessible exports and file optimization.
- **MED05:** Publication, attribution and feedback.
- **MED-C:** Capstone: publish a short tutorial with clear audio, captions and credits.

**Chain:** E11 + F08 → MED01 → MED02 → MED03 → MED04 → MED05 → MED-C.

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

These folders are **examples of intended paths**, not currently present. Keep screenshots, source examples and practice exercises in the same lesson folder when needed.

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

**First writing priority:** Z01, Z02 and Z03, followed by Z04. A beautiful advanced AI curriculum is not useful to a learner who cannot confidently find an app.

### Coverage and tracking

Track progress by **published and tested lessons**, not by the number of planned nodes.

| Area | Planned modules / gates | Published |
| --- | ---: | ---: |
| L0 confidence | 7 | 0 |
| L1 essential ICT | 12 | 0 |
| L2 shared foundation | 13 | 0 |
| L3 exploration | 14 | 0 |
| L4 specializations | See track details above | 0 |

**Counting note:** These are planning estimates derived from the node tables. New recovery lessons, intermediate steps, optional prerequisites and emerging specializations will change the counts. Keep a future machine-readable module registry as the source of truth once lesson publishing begins.

## 11. Topics reserved for future expansion

Add these **only after** their entry prerequisites and learner demand are defined:

- Digital accessibility, assistive technology and inclusive design (also reinforce across all tracks)
- Database administration and data engineering
- Research methods and academic computing
- Technical writing, documentation and teaching technology
- Quality assurance and software testing specialization
- 2D/3D graphics, animation and game development
- Blockchain fundamentals and distributed systems
- Financial technology and digital payments
- Agricultural technology and digital extension services
- Health informatics and public-sector digital services
- Advanced mathematics, calculus and linear algebra for ML
- AI research, model training and MLOps
- Cloud security, DevSecOps and reliability engineering
- Freelancing, workplace communication and digital career development
- Education technology and instructional design

To extend the graph, use this template:

~~~text
ID:
Title:
Level / track:
Why a learner needs this:
Must know before starting:
Learning outcome ("I can..."):
Simple everyday analogy:
Guided exercise:
Independent verification:
Prerequisite recovery:
Optional next nodes:
Required access / offline alternative:
Status:
~~~

## 12. Non-negotiable curriculum quality checks

Before publishing or rearranging a node, answer:

- Does this tutorial assume vocabulary or device skills that were never taught?
- Is the concept meaningful to a complete beginner?
- Can a learner **do** something by the end?
- Is every prerequisite named and linked to an actual lesson or a clearly marked planned node?
- Is there a recovery route for a learner who is stuck?
- Is the content usable with low-cost devices or a documented alternative?
- Does the exercise respect privacy, safety, permission and licensing?
- Have we shown what *success* looks like without pretending the learner is a professional after one lesson?
- Does the graph still allow at least one valid route from Z01 to every specialty capstone?
- Are planned versus published modules represented honestly?

**Governance:** This is a living document. Small, evidence-based improvements should be merged continuously; major changes to prerequisites should include a note explaining how existing learners can continue without losing progress.

---

**Current milestone:** Curriculum blueprint v0.1. **Next content milestone:** draft and novice-test Z01: *What is technology?*, then Z02–Z04. The graph is the map; the actual tutorials are the journey.

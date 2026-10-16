# Tutorial Graph: From Zero to Specialization

**Version:** 0.2 (expanded living curriculum blueprint)  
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
- **Status** = planned, drafting, review, published, or needs-update. All nodes in v0.2 are **planned**.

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
| L4 specializations | 34 tracks (18 original + 16 additional) | 0 |

**Counting note:** These are planning estimates; see Section 14 for the 16 additional tracks and app-level practice. New recovery lessons and sublessons will change counts. Keep a future machine-readable module registry as the source of truth once publishing begins.

## 11. Expanded curriculum: all previously deferred fields are now in the graph

**Change in v0.2:** None of the fields below are merely "future ideas" anymore. Each now has a prerequisite bridge, numbered conceptual lessons, named software-practice routes and a practical capstone. They are **planned**, not yet published. A student can still start at Z01, traverse the shared foundations, and enter any of these tracks through the bridge.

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

### DBE: Databases, administration and data engineering
- **DBE01:** Entities, tables, primary keys, relationships and normalization.
- **DBE02:** SQL create/read/update/delete and joins on invented practice data.
- **DBE03:** Import, clean, transform and validate datasets.
- **DBE04:** Database permissions, indexes, backups and migrations.
- **DBE05:** Introductory ETL/ELT, pipelines, scheduling, observability and failure recovery.
- **DBE-C:** Move a small public or synthetic dataset through a validated, restartable pipeline.
- **Sequence:** DAN05 + SDE03 → DBE01 → DBE02 → DBE03 → DBE04 → DBE05 → DBE-C.

### RES: Research methods and academic computing
- **RES01:** Research questions, hypotheses, variables and study design.
- **RES02:** Finding, judging, citing and organizing credible literature.
- **RES03:** Data collection, consent, sampling, ethics and reproducible notebooks.
- **RES04:** Descriptive analysis, uncertainty, interpretation and limitations.
- **RES05:** Reports, figures, citations, presentation and avoiding plagiarism.
- **RES-C:** Write and present an ethical, reproducible mini-study.
- **Sequence:** DAN01 + F12 → RES01 → RES02 → RES03 → RES04 → RES05 → RES-C.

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

### GMD: Digital illustration, 2D/3D design, animation and games
- **GMD01:** Assets, frames, timeline, layers, vector versus raster.
- **GMD02:** Illustration, sprites, character sheets and basic animation.
- **GMD03:** 3D meshes, scenes, transforms, camera and lighting.
- **GMD04:** Game objects, interactions, scoring, feedback and sound.
- **GMD05:** Playtesting, performance, accessibility and export.
- **GMD-C:** Deliver a small interactive game or an animated educational asset.
- **Sequence:** GRA03 → GMD01 → GMD02 → GMD03 (optional for 2D games); SDE02 + GMD02 → GMD04 → GMD05 → GMD-C.

### BLC: Blockchain and distributed systems
- **BLC01:** Ledgers, replication, consensus and trust assumptions.
- **BLC02:** Hashing, signatures, wallets and key custody concepts.
- **BLC03:** Smart contract logic and sandbox/test-network execution.
- **BLC04:** Gas, transaction lifecycle, failure cases and security.
- **BLC05:** Compare blockchain against an ordinary database; document when **not** to use it.
- **BLC-C:** Build a small, audited-for-learning local/testnet demonstration with no real funds.
- **Sequence:** SDE05 + NET01 → BLC01 → BLC02 → BLC03 → BLC04 → BLC05 → BLC-C.

### FIN: Financial technology and digital payments
- **FIN01:** Payments, wallets, bank transfers, balances and ledgers.
- **FIN02:** Payment initiation, asynchronous confirmations and webhooks.
- **FIN03:** Idempotency, reconciliation, retries and dispute handling.
- **FIN04:** Authentication, fraud prevention, data minimization and applicable compliance overview.
- **FIN05:** Sandbox integration, failure testing and customer support flows.
- **FIN-C:** Document and test a sandbox checkout with verified webhook handling and reconciliation.
- **Sequence:** BUS04 + SDE05 + SEC01 → FIN01 → FIN02 → FIN03 → FIN04 → FIN05 → FIN-C. Never use actual customers' money in tutorials.

### AGR: Agricultural technology and extension services
- **AGR01:** Farmer needs, crop calendars, livestock and responsible advice boundaries.
- **AGR02:** Digital farm records, local-language labels and offline data collection.
- **AGR03:** GIS, weather and satellite-data awareness; uncertainty and local validation.
- **AGR04:** Image collection, labelling, model limitations and extension-officer verification.
- **AGR05:** Offline-first mobile delivery, accessibility and farmer feedback.
- **AGR-C:** Prototype a consent-aware farm record or advisory workflow with clearly identified expert review.
- **Sequence:** F09 + DAN02 → AGR01 → AGR02 → AGR03 → AGR04 → AGR05 → AGR-C; GEO03 recommended before advanced AGR03.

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

### DEV: DevOps, DevSecOps and service reliability
- **DEV01:** Environments, source control, release lifecycle and secrets.
- **DEV02:** CI checks, dependency safety and artifact verification.
- **DEV03:** Containers, infrastructure configuration and safe deployment.
- **DEV04:** Logs, monitoring, error budgets, backups and incident response.
- **DEV05:** Rollbacks, disaster recovery drills and change control.
- **DEV-C:** Deploy, monitor, break safely in a lab, and recover a small service.
- **Sequence:** NET04 + SEC03 + SDE04 → DEV01 → DEV02 → DEV03 → DEV04 → DEV05 → DEV-C.

### CAR: Careers, freelancing and professional effectiveness
- **CAR01:** Interests, transferable skills, work ethics and realistic pathways.
- **CAR02:** Portfolios, CVs, cover letters and job-search verification.
- **CAR03:** Client discovery, scoping, estimates and professional proposals.
- **CAR04:** Contracts basics, records, invoicing, negotiation and safer payments.
- **CAR05:** Interviews, presentations, communication and continuing learning.
- **CAR-C:** Present a verifiable portfolio and complete a mock client brief.
- **Sequence:** F12 + BUS01 → CAR01 → CAR02 → CAR03 → CAR04 → CAR05 → CAR-C.

### EDU: Education technology and instructional design
- **EDU01:** Learner needs, learning objectives and prerequisite mapping.
- **EDU02:** Lesson sequencing, demonstrations, practice and cognitive load.
- **EDU03:** Quizzes, demonstrations of mastery and useful feedback.
- **EDU04:** Learning platforms, accessibility, offline delivery and analytics ethics.
- **EDU05:** Pilot with beginners, document confusion and revise.
- **EDU-C:** Publish a tested short course containing lessons, exercises and measurable outcomes.
- **Sequence:** F12 + UX01 → EDU01 → EDU02 → EDU03 → EDU04 → EDU05 → EDU-C.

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

**Critical change:** General knowledge alone is not a usable digital skill. Each specialty also contains individual tutorials for the **actual tools**, from first launch and clicking buttons through saving, troubleshooting, real work and independent delivery. The software lessons below are **planned nodes**, not claims that files, subscriptions or labs already exist.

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

The curriculum covers **concept mastery**, **software fluency**, and **portfolio work** independently. Knowing a software menu is not the same as understanding why the method is appropriate.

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
- All entries in this expanded catalogue start at **status: planned**; the existing published count remains zero until real lessons are created and checked.

## 14. Publishing, completeness and quality control (expanded)

Before adding a node, check: prerequisite path from Z01; target learner; one everyday analogy; one learning outcome; software/hardware access; a mini-project; a mastery test; recovery path; privacy/safety/accessibility; free or offline alternative; and links to the next useful modules.

**Lesson publishing sequence:** planned → drafting → novice review → technical review → published → periodically revalidated. The original per-module status meanings in Section 10 still apply.

### Curriculum coverage dashboard (planning, not completion)

| Scope | Planned design in v0.2 | Publication reality |
| --- | --- | --- |
| Shared beginning | Z, I, F, E levels and gates | Unpublished |
| Original specialties | 18 named specializations with capstones | Unpublished |
| Newly included specialties | 16 named specializations with capstones | Unpublished |
| Total specialization choices | **34 tracks**, with bridges and independent final projects | Unpublished |
| App-specific practice | Individual software tutorial IDs across beginner, software, data, creative, business, AI and advanced tool areas | Unpublished |
| Minimum per-tool depth | T.1–T.6 plus practical gate where appropriate | Templates/plans only |
| Data-flow diagrams | Overall and Level 1 DFD below | Diagram specification in this file |

**Careful counting:** Tool rows represent planned software tutorials; detailed sublesson expansion is exemplary, not yet authored. Avoid reporting the graph's planned IDs as completed classes. A future machine-readable registry should store ID, title, status, prerequisite IDs, tools, alternate pathways and review date, and automatically detect missing references and prerequisite cycles.

**Prioritized writing waves after the foundation:** first **ICT software labs**; then the general F/E samplers; then full AIA-T01 and ICT-T10 demonstrations; next one complete specialty capstone; then fill the rest of the 34 tracks based on beginner testing and learner demand. Do not let broad coverage dilute beginner explanations.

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

## 15. Data flow diagrams (DFD) of the learning graph

A **prerequisite graph** answers *"What must I learn before this?"* A **data flow diagram** answers *"What information moves between people, the curriculum system, activities, assessment and progress records?"* They are related but **not interchangeable**.

### DFD Level 0: The whole learning ecosystem

~~~mermaid
flowchart LR
    L["External entity: Learner"]
    T["External entity: Tutor / Reviewer"]
    SW["External entity: Software / practice environment"]
    P0(("P0: Beginner-to-specialist learning programme"))

    L -->|"Goals, initial ability, practice submissions"| P0
    P0 -->|"Learning route, lessons, feedback, credentials if earned"| L
    T -->|"Curriculum edits, assessment judgement"| P0
    P0 -->|"Work for review, learner support requests"| T
    P0 -->|"Exercise inputs and tool instructions"| SW
    SW -->|"Practice artifacts, execution results, errors"| P0
~~~

### DFD Level 1: Lesson selection, tool practice, assessment and publication

~~~mermaid
flowchart TB
    Learner["External: Learner"]
    Author["External: Tutor / Curriculum author"]
    Tools["External: Practice software / sandbox"]

    P1(("1. Assess entry skills"))
    P2(("2. Select valid learning path"))
    P3(("3. Deliver concept + one-tool lesson"))
    P4(("4. Run practice and collect evidence"))
    P5(("5. Evaluate mastery and recommend recovery"))
    P6(("6. Review and publish tutorials"))
    P7(("7. Assemble portfolio and completion summary"))

    D1[("D1: Curriculum nodes + prerequisite edges")]
    D2[("D2: Lessons, tool guides + sample assets")]
    D3[("D3: Learner progress + mastery evidence")]
    D4[("D4: Reviewed project + portfolio records")]

    Learner -->|"Goals and entry demonstration"| P1
    P1 -->|"Initial capability profile"| D3
    D3 -->|"Mastery status and missing prerequisites"| P2
    D1 -->|"Available nodes, gates and prerequisite edges"| P2
    P2 -->|"Selected learning route"| Learner
    P2 -->|"Next approved module ID"| P3
    D2 -->|"Concept lessons, instructions and assets"| P3
    P3 -->|"Lesson and guided instructions"| Learner
    P3 -->|"Safe practice inputs"| Tools
    Learner -->|"Independent task submission"| P4
    Tools -->|"Output, errors and files"| P4
    P4 -->|"Artifact and demonstration evidence"| P5
    P5 -->|"Assessment decision and feedback"| Learner
    P5 -->|"Mastery, retries and recovery needs"| D3
    P5 -->|"Successful project evidence"| P7
    D3 -->|"Verified completion history"| P7
    P7 -->|"Portfolio summary and next-path advice"| Learner
    P7 -->|"Project record"| D4
    Author -->|"Draft lessons, prerequisites, review decisions"| P6
    P6 -->|"Validated nodes and edges"| D1
    P6 -->|"Published tutorials and tool guides"| D2
    D4 -->|"Learner project feedback, with consent"| P6
~~~

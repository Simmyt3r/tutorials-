# Tutorials

Practical, step-by-step learning from first device use to technical specialization. Lessons combine explanations, guided work, independent tasks, worked answers and assessment rubrics.

**Recorded inventory:** 561 authored Markdown lessons across foundations, cross-cutting strands and 37 specialization tracks, plus [25 Sacred infrastructure labs](Sacred/README.md). Authored material is available to read; software execution, specialist review and novice validation have separate evidence requirements.

## Start learning

| Your goal | Open |
| --- | --- |
| Choose a starting point and follow a practical route | [Learning guide](docs/LEARNING_GUIDE.md) |
| Browse every main lesson by subject and ID | [561-lesson catalogue](docs/LESSON_CATALOG.md) |
| Learn device basics from zero | [Z01: What is technology?](tutorials/Z01.md) |
| Practise everyday digital tasks | [I01: Files, folders and storage](tutorials/I01.md) |
| Understand prerequisites and choose a specialization | [Curriculum graph](tutorial%20graph.md) |
| Explore cloud-platform internals through local simulations | [Sacred library](Sacred/README.md) |

The main journey is **device confidence → everyday ICT → general foundations → field exploration → specialization → portfolio**. Learning-to-learn, communication, accessibility and digital citizenship accompany the technical work.

For each lesson: check prerequisites, follow the example, attempt a changed-data task independently, compare results and keep evidence. Each lesson's own rubric determines readiness. The learning guide includes phone-first options, limited-data practice, progress tracking and recovery advice.

## Contribute and verify

See [CONTRIBUTING](CONTRIBUTING.md) for reporting problems, improving lessons and running checks. Use the [tutorial template](TUTORIAL_TEMPLATE.md) for new material.

- [TODO and review checklist](TODO.md)
- [Assessment evidence template](docs/ASSESSMENT_EVIDENCE_TEMPLATE.md)
- [Beginner pilot protocol](docs/ICT_BEGINNER_PILOT.md)
- [Rights and practice-data policy](docs/CONTENT_RIGHTS_AND_PRACTICE_DATA_POLICY.md)
- [Structural CI workflow](.github/workflows/tutorial-integrity.yml)

A passing structural check establishes file/link/dependency properties, not that a learner mastered a tool. This repository is a collection of learning manuscripts and local examples; it does not yet contain a runnable learning application.

## Detailed inventory and historical release notes

The retained notes below include older counts and authoring queues. Use the catalogue, current files and TODO for navigation; dated records describe their own snapshots.

<details>
<summary>Open the previous detailed index and release history</summary>

## Retained detailed index

**Curriculum inventory (22 October 2026):** 561 authored Markdown tutorials in `tutorials/`, including 20 fine-grained spreadsheet, AI-assistant and QGIS lessons. This is a manuscript count, not evidence of classroom-tested competencies. The Web Development series (WEB01–WEB06, WEB-C, WEB-T01–WEB-T13) is authored in full.

**Historical-note convention:** Older batch summaries below record the status at the time they were written. For current authoring gaps, use the latest inventory and TODO checklist rather than a historical “next planned” sentence.

A growing collection of practical, step-by-step technical tutorials, examples, and exercises.

**New infrastructure knowledge library:** [Sacred: 25 cloud-platform internals and mini-service labs](Sacred/README.md). Includes provider-inspired tutorials for hosting, DNS, Vercel, Aiven, Hugging Face, Supabase, Neon, registries, authentication, email and monitoring, plus a local Python engine and separate testing workflow. This is a local educational model, **not a production cloud service**.

> **Status:** The repository contains 561 authored Markdown tutorials across beginner foundations, DFDs, 37 specialization tracks, cross-cutting strands and software-practice labs. The current graph audit found files for all 561 distinct lesson IDs it explicitly names. Authoring is not the same as live software execution, technical review or novice validation; those release gates remain ongoing. There is not yet a runnable learning application.

## About this project

The goal of **Tutorials** is to help learners move from understanding a concept to using it in practice. Lessons will focus on clear explanations, reproducible steps, and hands-on exercises.

The graph is the learning roadmap. A lesson is available as written material when its standalone Markdown file exists; named-tool execution and mastery are verified only when separately recorded. Do not mistake a planned node for a written tutorial, or a written tutorial for a tested course.

## Learning roadmap

Start with **[Tutorial Graph v0.3](tutorial%20graph.md)**, our **zero-to-specialization** roadmap for learners who may never have used a computer. It currently defines **37 specialization tracks**, **206 individually named software-practice tutorial nodes**, prerequisite bridges, hands-on gates, and three Mermaid **data-flow diagrams (DFDs)**. It now also defines **30 soft-skills modules**, learning-to-learn and media-literacy strands, plus new computer hardware and computer science pathways.

The journey is **device confidence → everyday ICT → general technology understanding → field exploration → specialization → a practical portfolio**. **Soft skills, critical thinking, study habits and digital citizenship run alongside every stage**, instead of waiting until the end. Every software module follows **meet the tool → safe access → guided task → independent repetition → mini-project → troubleshooting and sharing**. The graph is a plan: nodes are available only when their lessons have been written and tested.

## Published tutorials and authoring roadmap

- **[DFD01: Understanding and Drawing a Level 1 Data Flow Diagram](tutorials/DFD01.md):** DFD fundamentals, Level 1 learning-system model, diagrams, examples and assessment rubric.
- **[DFD02: Level 2 Assessment, Feedback and Learner Recovery DFD](tutorials/DFD02.md):** seven subprocesses, parent–child balancing, practice and worked solutions.
- **[DFD03: Balancing, Error Detection and Data Dictionaries](tutorials/DFD03.md):** repair flawed diagrams, analyze real-world cases and document flows precisely.
- **[DFD04: Practical diagrams.net DFD](tutorials/DFD04.md):** first-time editor navigation, directed connectors, Level 1 drawing, saving and safe export.
- **[DFD05: Practical Mermaid Markdown DFD](tutorials/DFD05.md):** create and render Markdown diagrams, debug source, verify data flow and maintain changes.

### Start here if you are new to technology

- **[Z01: What Is Technology?](tutorials/Z01.md):** familiar objects, technology versus digital technology, hardware/software and a discovery-card project.
- **[Z02: Meet a Phone and a Computer](tutorials/Z02.md):** identify and handle phone, laptop and desktop parts; input, output, storage and safe device use.
- **[Z03: Turn On, Unlock and Navigate](tutorials/Z03.md):** authorized Android and Windows practice, open/return from safe apps, recover from mistakes and lock devices.
- **[Z04: Touch, Type, Click and Scroll](tutorials/Z04.md):** learn touch, pointer and typing controls, fix mistakes, scroll safely and finish independent tasks.
- **[Z05: What Are Apps, Files and Folders?](tutorials/Z05.md):** distinguish files from apps, organize folders, and safely save, rename, copy and find practice work.
- **[Z06: Practice Without Fear](tutorials/Z06.md):** correct safe errors, find notes, ask for help and distinguish safe recovery from stop-and-ask cases.
- **[ZG: Level 0 Practical Gate](tutorials/ZG.md):** observed assessment of device navigation, text correction, saving/retrieval, recovery and responsible use.

Each lesson offers a paper or low-connectivity pathway. These are complete **written** lessons; novice classroom validation remains pending.

### Level 1: Essential ICT

- **[I01: Files, Folders and Storage](tutorials/I01.md):** create and organize files, rename, copy, move, search, verify a second-storage backup and practice restoration on Windows/Android.
- **[I02: Internet, Wi-Fi and Mobile Data](tutorials/I02.md):** join an approved Wi-Fi network, distinguish Wi-Fi from internet access, troubleshoot connectivity, understand prepaid data use and protect privacy.
- **[I03: Browsers and Useful Searches](tutorials/I03.md):** browser navigation, better search queries, source evaluation, tabs, downloads and safe web research.
- **[I04: Accounts, Passwords and Verification](tutorials/I04.md):** unique-password strategy, password managers, MFA, passkeys, phishing resistance and recovery planning.
- **[I05: Email, Messaging and Netiquette](tutorials/I05.md):** professional email structure, To/Cc/Bcc, attachments, Reply/Reply All/Forward, group-chat etiquette and phishing-resistant communication.
- **[I06: Documents and Typing](tutorials/I06.md):** build a clean one-page document, format text and lists, proofread, save/reopen, and export a verified PDF using LibreOffice or Google Docs.
- **[I07: Spreadsheets in Daily Life](tutorials/I07.md):** learn rows, columns and cells; build formulas and a simple budget; format money; copy formulas; sort safely; and verify totals.
- **[I08: Presentations, Images and PDFs](tutorials/I08.md):** create a concise presentation, use images responsibly, add accessibility text, present slides and export/verify a PDF.
- **[I09: Forms, Downloads and Online Services](tutorials/I09.md):** prepare and review online forms, upload the correct file, respect browser download warnings, verify confirmations and handle service/payment evidence safely.
- **[I10: Scams, Privacy and Digital Footprints](tutorials/I10.md):** recognize manipulation patterns, verify suspicious requests independently, protect sensitive data, review privacy controls and recover after mistakes.
- **[I11: Collaboration and Digital Organization](tutorials/I11.md):** organize shared work, choose Viewer/Commenter/Editor access, avoid oversharing, review permissions and manage versions.
- **[IG: Level 1 Practical Gate](tutorials/IG.md):** observed end-to-end assessment combining file organization, document and budget creation, PDF export, email/sharing, form submission, scam judgment and retrieval.

The authored Level 1 sequence is now complete: I01–I11 plus IG, each with practical activities, diagrams, exercises, marking rubrics and offline/low-access alternatives. Live novice testing remains outstanding.

### Level 2: Shared General Foundation

- **[F01: Problems and Step-by-Step Thinking](tutorials/F01.md):** define problems, separate symptoms from causes, decompose tasks, identify constraints and dependencies, test procedures and troubleshoot systematically.
- **[F02: Patterns, Logic and Decisions](tutorials/F02.md):** recognize sequence and repetition, use IF/ELSE and AND/OR/NOT logic, build decision tables/flowcharts, test boundaries and trace pseudocode.
- **[F03: Practical Numeracy](tutorials/F03.md):** work with fractions, percentages, discounts, ratios, rates, units, averages and reasonableness checks using everyday examples.
- **[F04: Data Literacy](tutorials/F04.md):** structure and clean small datasets, detect missing/duplicate/outlier problems, calculate summaries and choose honest charts.
- **[F05: How Software Works](tutorials/F05.md):** trace input, processing, output, state, storage, operating-system services and failures.
- **[F06: Internet, Websites and APIs](tutorials/F06.md):** trace browser requests through URLs, DNS, HTTP/HTTPS, servers, APIs and JSON.
- **[F07: Beginner Programming Logic](tutorials/F07.md):** use variables, conditions, loops, functions, trace tables and test cases.
- **[F08: Visual Communication and Design](tutorials/F08.md):** apply hierarchy, alignment, spacing, contrast and accessibility to a practical notice.
- **[F09: Users, Products and Customer Needs](tutorials/F09.md):** interview responsibly, separate evidence from assumptions and define a user problem before building.
- **[F10: AI Awareness and Responsible Use](tutorials/F10.md):** distinguish rules from models, verify AI output, protect data and document limitations.
- **[F11: Money and Business Fundamentals](tutorials/F11.md):** calculate costs, revenue, profit and break-even while reasoning about value, cash timing and risk.
- **[F12: Research, Communication and Teamwork](tutorials/F12.md):** build focused research questions, evaluate sources, synthesize evidence and improve work through feedback.
- **[FG: Level 2 Practical Gate](tutorials/FG.md):** integrate F01–F12 into a synthetic community-service proposal with a 100-point observed rubric.

The complete Level 2 sequence, F01–F12 plus FG, is now authored. Classroom and practical-gate validation remain pending.

### Level 3: Field Samplers

- **[E01: Web Development Sampler](tutorials/E01.md):** build a small offline HTML/CSS personal page and reflect on whether web development is a good specialization fit.
- **[E02: Software Development Sampler](tutorials/E02.md):** translate a requirement into pseudocode/code, test boundaries and debug a tiny program.
- **[E03: Data Analysis Sampler](tutorials/E03.md):** clean synthetic data, calculate summaries, build an honest chart and state limitations.
- **[E04: Graphic and Visual Design Sampler](tutorials/E04.md):** work from a brief to sketches, a logo concept and an accessible flyer.
- **[E05: Artificial Intelligence Sampler](tutorials/E05.md):** design a narrow AI task, test expected answers, fact-check output and document privacy/fallback.
- **[E06: Business and Entrepreneurship Sampler](tutorials/E06.md):** turn customer evidence into a value proposition, simple economics and a tiny validation pilot.
- **[E07: Cybersecurity Sampler](tutorials/E07.md):** identify assets, threats, vulnerabilities and controls in an authorized fictional environment.
- **[E08: Networks and Cloud Sampler](tutorials/E08.md):** draw a device-to-service topology and reason about DNS, routing, cloud dependencies and failures.
- **[E09: Mobile Applications Sampler](tutorials/E09.md):** sketch a phone-app workflow, model states and permissions, then test the prototype with another user.
- **[E10: Maps and Environmental Data Sampler](tutorials/E10.md):** map locations, use layers/legends, interpret a simple thematic pattern and communicate accuracy/privacy.
- **[E11: Media and Content Production Sampler](tutorials/E11.md):** storyboard, edit, caption and verify a short educational clip using lawful media.

The complete Level 3 sampler sequence, E01–E13 plus EG, is now authored. Classroom and guided-career validation remain pending.

### Learning how to learn

- **[LRN-G: Study Independence Gate](tutorials/LRN-G.md):** demonstrate a previously taught skill after a delay with reduced scaffolding and honest remediation.
- **[LRN01: Ask for Help and Retry](tutorials/LRN01.md):** describe task, expected result and actual result, ask a useful question and retry safely.
- **[LRN02: Follow and Explain Short Instructions](tutorials/LRN02.md):** follow a short sequence, clarify uncertainty and explain the steps back.
- **[LRN03: Keep a Learning Notebook](tutorials/LRN03.md):** store concise notes, evidence and corrected examples without turning notes into a credential vault.
- **[LRN04: Plan Short Learning Sessions and Breaks](tutorials/LRN04.md):** build realistic weekly practice around wellbeing, access constraints and review.
- **[LRN05: Recall, Spacing and Interleaving](tutorials/LRN05.md):** revisit skills later, use different data and reduce dependence on the original steps.
- **[LRN06: Read Unfamiliar Explanations](tutorials/LRN06.md):** annotate unfamiliar technical material, identify prerequisite gaps and ask precise questions.

The complete LRN strand, LRN-G and LRN01–LRN08, is authored. Live learner validation remains pending.

### Digital citizenship and critical media literacy

- **[DCL01: Claim, Opinion, Advertisement or Fact?](tutorials/DCL01.md):** classify statements and identify the evidence needed before treating a claim as fact.
- **[DCL02: Evaluate Website Purpose, Source and Date](tutorials/DCL02.md):** compare publishers, purpose, currency and evidence trails.
- **[DCL03: Manipulation, False Urgency and Misleading Media](tutorials/DCL03.md):** detect clickbait/manipulation and verify context before sharing.
- **[DCL04: Copyright, Citation, Licensing and Attribution](tutorials/DCL04.md):** distinguish citation from permission and credit reusable media responsibly.
- **[DCL05: Respectful Online Conduct, Consent and Boundaries](tutorials/DCL05.md):** handle sharing, disagreement, privacy and escalation respectfully.
- **[DCL06: Association, Correlation, Causation and Uncertainty](tutorials/DCL06.md):** critique misleading graphs and causal claims.
- **[DCL07: Verify AI-Generated and Synthetic Media](tutorials/DCL07.md):** use provenance, context and corroboration instead of brittle visual guesses.
- **[DCL08: Technology Consequences and Ethical Impact](tutorials/DCL08.md):** examine stakeholder, privacy, accessibility, safety, abuse and environmental impacts.

The complete DCL strand, DCL01–DCL08 plus [DCL-G: Evidence-Based Digital Judgement Gate](tutorials/DCL-G.md), is authored. Live learner validation remains pending.

### Soft skills: complete written strand

- **[SFT01: Self-Expression and Asking for Help](tutorials/SFT01.md):** describe goals, observations and requests clearly without exposing secrets.
- **[SFT02: Active Listening](tutorials/SFT02.md):** paraphrase requirements, identify assumptions and clarify missing details.
- **[SFT03: Respect, Empathy and Boundaries](tutorials/SFT03.md):** support peers respectfully while preserving consent, privacy and agency.
- **[SFT04: Basic Confidence and Self-Efficacy](tutorials/SFT04.md):** attempt, check, request support and retry without personality-based scoring.
- **[SFT05: Personal Responsibility and Honesty](tutorials/SFT05.md):** report and correct mistakes without hiding evidence.
- **[SFT06: Time Awareness and Reliability](tutorials/SFT06.md):** make realistic commitments, report blockers and renegotiate early.
- **[SFT-G1: Foundation Soft-Skills Gate](tutorials/SFT-G1.md):** demonstrate the Stage A behaviors in an observed shared-file task.
- **[SFT07: Clear Oral, Written and Visual Communication](tutorials/SFT07.md):** explain a process for a real audience and test understanding.
- **[SFT08: Critical Thinking and Evidence](tutorials/SFT08.md):** separate claims, evidence, assumptions, alternatives and uncertainty.

The complete written soft-skills strand is now authored: SFT01–SFT30, SFT-G1, SFT-G2, SFT-G3 and SFT-C. Live learner, gate and capstone validation remain pending.

Final Stage D and capstone lessons:

- **[SFT27: Ethical Judgement and Integrity](tutorials/SFT27.md):** refuse falsification, preserve evidence and escalate responsibly.
- **[SFT28: Mentoring, Coaching and Teaching Peers](tutorials/SFT28.md):** support a beginner with diagnosis, hints, scaffold reduction and transfer.
- **[SFT29: Resilience, Constructive Stress Management and Boundaries](tutorials/SFT29.md):** create sustainable recovery plans without glorifying exhaustion.
- **[SFT30: Cross-Cultural Collaboration and Inclusive Teamwork](tutorials/SFT30.md):** collaborate across language, access and scheduling differences without stereotypes.
- **[SFT-C: Professional Soft-Skills Capstone](tutorials/SFT-C.md):** deliver a realistic team/client project end-to-end with individual evidence, ethics and accessibility.

### ACC: Digital accessibility and assistive technology

- **[ACC01: Diverse Access Needs and Disability-Inclusive Design](tutorials/ACC01.md):** identify design barriers without stereotyping disabled people.
- **[ACC02: Readability, Captions, Alt Text, Contrast and Content Structure](tutorials/ACC02.md):** repair accessible content using current WCAG-oriented practices.
- **[ACC03: Keyboard Navigation, Focus Order, Accessible Forms and Error Messages](tutorials/ACC03.md):** audit keyboard use, focus, labels and error recovery.
- **[ACC04: Screen Readers, Magnification, Speech Input and Assistive Technologies](tutorials/ACC04.md):** observe how structure and semantics affect assistive-technology interaction.
- **[ACC-C: Accessibility Repair Capstone](tutorials/ACC-C.md):** capstone specification for auditing and repairing an inaccessible resource with before/after evidence.

ACC01–ACC05 plus ACC-C are fully authored in writing. Live disabled-user validation remains pending.

### AGR: Agricultural technology and digital extension

- **[AGR01: Farmer Needs, Crop Calendars, Livestock and Responsible Advice Boundaries](tutorials/AGR01.md):** capture farmer context and escalate uncertain/high-impact advice.
- **[AGR02: Digital Farm Records, Local-Language Labels and Offline Data Collection](tutorials/AGR02.md):** design minimal, offline-first records with safe synchronization.
- **[AGR03: GIS, Weather and Satellite Data Awareness](tutorials/AGR03.md):** interpret location, forecasts and vegetation indices with uncertainty and field validation.
- **[AGR04: Image Collection, Labelling, Model Limitations and Expert Verification](tutorials/AGR04.md):** build higher-quality labelled image workflows with uncertainty and expert correction.
- **[AGR05: Offline-First Mobile Delivery, Accessibility and Farmer Feedback](tutorials/AGR05.md):** deliver advisory content offline with freshness, feedback and escalation.
- **[AGR-C: Agricultural Technology Capstone](tutorials/AGR-C.md):** integrate consent-aware records, offline delivery, uncertainty, expert review and feedback.

The full written AGR specialization is authored. Field, farmer and extension-officer validation remain pending.

### AIA: Applied AI and generative AI

- **[AIA01: What AI Can and Cannot Do](tutorials/AIA01.md):** compare deterministic rules, conventional software and trained models by task fit and failure risk.
- **[AIA02: Prompts, Structured Tasks, Grounding and Human Review](tutorials/AIA02.md):** structure AI tasks, ground them in evidence, test outputs and define human fallback.
- **[AIA-C: Applied AI Capstone](tutorials/AIA-C.md):** capstone specification for an evaluated AI-assisted workflow with tests, limitations and fallback.

The full written AIA specialization, AIA01–AIA05 plus AIA-C, is authored. Live system validation remains pending.

- **[AIA03: Data Privacy, Hallucinations, Bias, Copyright and Safe Use](tutorials/AIA03.md):** convert privacy, factuality, fairness and source/security concerns into testable controls.
- **[AIA04: AI APIs, Local Models, Retrieval and Basic Integration](tutorials/AIA04.md):** integrate a model behind safe server-side boundaries with retrieval, validation and fallback.
- **[AIA05: Evaluation, Failure Cases, Cost, Security and Monitoring](tutorials/AIA05.md):** create repeatable release evaluations, failure categories, monitoring and rollback rules.

### AIR: AI research, model development and MLOps

- **[AIR01: Papers, Baselines and Measurable Hypotheses](tutorials/AIR01.md):** turn literature into a falsifiable experiment plan.
- **[AIR02: Lawful Dataset Curation, Deduplication and Provenance](tutorials/AIR02.md):** prepare leakage-aware data splits and a dataset card.
- **[AIR03: Frameworks, Tensors, Training Loops and Fine-Tuning](tutorials/AIR03.md):** understand and run CPU-friendly training loops with validation/checkpoints.
- **[AIR04: Evaluation, Ablations, Robustness, Fairness and Reproducibility](tutorials/AIR04.md):** compare models beyond a single metric.
- **[AIR05: Experiment Tracking, Registries, Monitoring and Rollback](tutorials/AIR05.md):** make model experiments traceable and releases reversible.
- **[AIR-C: AI Research and MLOps Capstone](tutorials/AIR-C.md):** reproduce a modest model comparison and publish evaluation, lineage and model-card evidence.

The full written AIR specialization is authored. Live replication and deployment validation remain pending.

### BLC: Blockchain and distributed systems

- **[BLC01: Ledgers, Replication, Consensus and Trust Assumptions](tutorials/BLC01.md):** explain shared state, consensus and when the trust model justifies distributed-ledger complexity.
- **[BLC02: Hashing, Signatures, Wallets and Key Custody](tutorials/BLC02.md):** distinguish hashes, signatures, addresses, wallets and critical key material using test-only examples.
- **[BLC03: Smart Contract Logic and Sandbox/Test-Network Execution](tutorials/BLC03.md):** test small stateful contracts and authorization paths locally/testnet only.
- **[BLC04: Gas, Transaction Lifecycle, Failure Cases and Security](tutorials/BLC04.md):** trace transactions and reason about resource, authorization and contract-failure risks.
- **[BLC05: Blockchain Versus an Ordinary Database](tutorials/BLC05.md):** compare trust, governance, privacy, cost and performance, including explicit reasons not to use blockchain.
- **[BLC-C: Blockchain Local/Testnet Capstone](tutorials/BLC-C.md):** complete a no-real-funds learning demonstration with security evidence and a mandatory database comparison.

The full written BLC specialization is authored. Only local/test-network practice with no real funds is permitted; live learner/security validation remains pending.

### BUS: Business development and entrepreneurship

- **[BUS01: Discover and Validate a Real Customer Problem](tutorials/BUS01.md):** gather evidence about a specific customer problem before pitching a solution.
- **[BUS02: Market, Alternatives, Customers and Competitor Research](tutorials/BUS02.md):** build a reachable-market and alternatives map using transparent evidence and assumptions.
- **[BUS03: Value Proposition, Business Model and Simple Economics](tutorials/BUS03.md):** connect customer value to revenue, costs, contribution and break-even assumptions.
- **[BUS04: Pricing, Cash Flow, Records, Risk and Relevant Compliance Basics](tutorials/BUS04.md):** model cash timing, maintain basic records and verify current Nigerian CAC/NRS obligations from official sources.
- **[BUS-C: Business Validation Capstone](tutorials/BUS-C.md):** capstone specification for a small measured and ethical business-validation pilot.

The full written BUS specialization is authored: BUS01–BUS06 plus BUS-C. Live customer/pilot validation remains pending.

### CAR: Careers, freelancing and professional effectiveness

- **[CAR01: Interests, Transferable Skills, Work Ethics and Realistic Pathways](tutorials/CAR01.md):** map real evidence to plausible pathways and identify gaps without personality determinism.
- **[CAR02: Portfolios, CVs, Cover Letters and Job-Search Verification](tutorials/CAR02.md):** build truthful application evidence, protect sensitive data and verify opportunities.
- **[CAR03: Client Discovery, Scoping, Estimates and Professional Proposals](tutorials/CAR03.md):** turn vague requests into explicit scope, assumptions, estimates and change handling.
- **[CAR04: Contracts Basics, Records, Invoicing, Negotiation and Safer Payments](tutorials/CAR04.md):** record terms, milestones, invoices and safer-payment evidence while respecting legal-advice boundaries.
- **[CAR05: Interviews, Presentations, Communication and Continuing Learning](tutorials/CAR05.md):** explain verifiable work, handle unknowns honestly and build a 90-day learning plan.
- **[CAR-C: Career and Freelancing Capstone](tutorials/CAR-C.md):** present a verifiable portfolio, verify an opportunity and complete a mock client engagement.

The full written CAR specialization is authored. Live recruiter/client validation remains pending.

### CSC: Computer science and algorithmic foundations

- **[CSC01: Information Representation — Bits, Encodings and Computational Models](tutorials/CSC01.md):** explain how numbers, text and simple images are represented and interpreted.
- **[CSC-C: Computer Science Capstone](tutorials/CSC-C.md):** capstone specification for an algorithmically interesting program with correctness tests and performance notes.

The full written CSC specialization is authored: CSC01–CSC07 plus CSC-C. Live learner validation remains pending.

### DAN: Data analysis and business intelligence

- **[DAN01: Good Questions, Data Collection, Quality and Ethics](tutorials/DAN01.md):** define measurable questions, units of observation, quality rules and ethical data boundaries.
- **[DAN02: Spreadsheet Formulas, Cleaning, Filtering and Pivots](tutorials/DAN02.md):** preserve raw data, document cleaning, audit formulas and verify grouped summaries.
- **[DAN03: Charts, Storytelling and Dashboards](tutorials/DAN03.md):** select honest visualizations, use meaningful denominators and communicate findings with limitations.
- **[DAN-C: Data Analysis and BI Capstone](tutorials/DAN-C.md):** capstone specification for a documented, reproducible analysis with actionable findings.

The full written DAN specialization is authored: DAN01–DAN06 plus DAN-C. Live learner/stakeholder validation remains pending.

### DBE: Databases, administration and data engineering

- **[DBE01: Entities, Tables, Primary Keys, Relationships and Normalization](tutorials/DBE01.md):** design relational schemas from messy flat data and explain anomalies.
- **[DBE02: SQL CRUD and Joins on Invented Practice Data](tutorials/DBE02.md):** create disposable schemas and modify/query them safely using constraints and transactions.
- **[DBE03: Import, Clean, Transform and Validate Datasets](tutorials/DBE03.md):** stage, profile, transform, quarantine and validate imported data without silent loss.
- **[DBE04: Database Permissions, Indexes, Backups and Migrations](tutorials/DBE04.md):** apply least privilege, justify indexes, verify restores and plan reversible schema changes.
- **[DBE05: ETL/ELT Pipelines, Scheduling, Observability and Failure Recovery](tutorials/DBE05.md):** build restartable data flows with run state, idempotency and visible failure handling.
- **[DBE-C: Database and Data Engineering Capstone](tutorials/DBE-C.md):** move a synthetic/public dataset through a validated, restartable pipeline with failure drills.

The full written DBE specialization is authored. Live learner/system validation remains pending.

### DEV: DevOps, DevSecOps and service reliability

- **[DEV01: Environments, Git Releases and Secret Handling](tutorials/DEV01.md):** practice isolated environments, reviewed releases and safe configuration.
- **[DEV02: CI Checks, Dependency Safety and Build Artifacts](tutorials/DEV02.md):** run unit tests, study secure CI and document dependency/artifact evidence.
- **[DEV03: Containers, Configuration and Safe Lab Deployment](tutorials/DEV03.md):** package and smoke-test a local-only, non-production web service.
- **[DEV04: Observability, Service Targets, Backups and Incident Triage](tutorials/DEV04.md):** calculate measured indicators, error budgets and safe response plans.
- **[DEV05: Rollback Decisions, Disaster Recovery and Change Control](tutorials/DEV05.md):** simulate release recovery and distinguish code rollback from state recovery.
- **[DEV-C: DevOps and Reliability Capstone](tutorials/DEV-C.md):** isolate, release, monitor, simulate controlled failures, recover and document evidence.

The DEV written specialization is now authored. Tool-version checks, practical lab runs and supervised learner assessment remain pending.

### DSC: Data science

- **[DSC01: Python Notebooks and Reproducible Environments](tutorials/DSC01.md):** create an isolated Python environment, run Jupyter and verify notebook state.
- **[DSC02: Cleaning Tables with pandas and Missing-Value Decisions](tutorials/DSC02.md):** deduplicate, inspect missingness and verify grouped summaries.
- **[DSC03: Sampling, Probability, Distributions and Statistical Uncertainty](tutorials/DSC03.md):** calculate proportions and uncertainty while recognizing sampling bias.
- **[DSC04: Exploratory Analysis, Honest Charts and Hypothesis Building](tutorials/DSC04.md):** explore synthetic data, label plots and distinguish evidence from hypotheses.
- **[DSC05: Experiments, Causal Cautions, Validation and Reporting](tutorials/DSC05.md):** design responsible comparisons and avoid causal overstatement.
- **[DSC-C: Data Science Capstone](tutorials/DSC-C.md):** complete a provenance-aware reproducible investigation with a 100-point rubric.

The DSC written specialization is now authored. Independent environment execution, novice review and capstone evaluation remain pending.

Additional authored workplace/leadership lessons:

- **[SFT18: Presentation and Explanation](tutorials/SFT18.md):** explain a problem, evidence, solution and next step to a defined audience.
- **[SFT19: Collaboration Across Differences](tutorials/SFT19.md):** restate perspectives, clarify assumptions and agree on responsibilities inclusively.
- **[SFT20: Conflict Resolution and Difficult Conversations](tutorials/SFT20.md):** separate facts, impact, interests, repair and escalation.
- **[SFT21: Customer Service and Complaint Handling](tutorials/SFT21.md):** acknowledge, verify, act truthfully and follow through.
- **[SFT22: Adaptability and Learning from Failure](tutorials/SFT22.md):** revise methods based on observed failure and retest.
- **[SFT-G3: Exploration Soft-Skills Gate](tutorials/SFT-G3.md):** run a team demo, discussion, feedback cycle and documented revision.
- **[SFT23: Leadership Without Intimidation](tutorials/SFT23.md):** coordinate purpose, participation, delegation and respectful accountability.
- **[SFT24: Facilitation and Effective Meetings](tutorials/SFT24.md):** run purposeful inclusive meetings with decision/action records.
- **[SFT25: Negotiation and Ethical Persuasion](tutorials/SFT25.md):** negotiate scope/price transparently with voluntary agreement or respectful no-deal.
- **[SFT26: Stakeholder Management and Expectation Setting](tutorials/SFT26.md):** communicate project risks, options and commitments accurately.

Additional authored lessons:

- **[SFT09: Practical Problem-Solving](tutorials/SFT09.md):** compare feasible approaches and trade-offs against explicit constraints.
- **[SFT10: Creative Thinking](tutorials/SFT10.md):** generate, reframe, prototype and test alternatives.
- **[SFT11: Emotional Awareness and Self-Regulation](tutorials/SFT11.md):** recognize frustration, use safe coping/break strategies and return to the task.
- **[SFT12: Collaboration and Role Clarity](tutorials/SFT12.md):** define roles, dependencies, handoffs and individual contributions.
- **[SFT13: Constructive Feedback](tutorials/SFT13.md):** give evidence-based, respectful, actionable feedback.
- **[SFT14: Receiving Correction and Improving Work](tutorials/SFT14.md):** evaluate feedback, clarify, revise and document changes.
- **[SFT15: Decision-Making and Prioritization](tutorials/SFT15.md):** prioritize with explicit criteria, dependencies and trade-offs.
- **[SFT16: Personal Organization and Initiative](tutorials/SFT16.md):** plan, track and finish independent work within scope.
- **[SFT-G2: General Foundation Soft-Skills Gate](tutorials/SFT-G2.md):** solve and present a community problem in a pair with individual evidence.
- **[SFT17: Professional Writing and Messaging](tutorials/SFT17.md):** write actionable status updates and follow-ups with clear owners and dates.
- **[TODO.md](TODO.md):** full production checklist for foundational lessons, all 37 specialties, software tools and remaining lesson production.
- **[TUTORIAL_TEMPLATE.md](TUTORIAL_TEMPLATE.md):** mandatory beginner-friendly structure for every future tutorial file.

**Format decision:** Every actual tutorial is a standalone **.md** file under tutorials/. Mermaid diagrams can render directly in supported Markdown viewers, and each important diagram also needs a written text alternative. Supporting assets are allowed, but cannot replace the actual Markdown tutorial.

## Getting started

Clone the repository:

```bash
git clone https://github.com/Simmyt3r/tutorials-.git
cd tutorials-
```

There is no application to install, build, or run. To work through an available Markdown tutorial:

1. If you are a complete beginner, start with [Z01](tutorials/Z01.md), then [Z02](tutorials/Z02.md), [Z03](tutorials/Z03.md), [Z04](tutorials/Z04.md), [Z05](tutorials/Z05.md), [Z06](tutorials/Z06.md) and [ZG](tutorials/ZG.md), then take [I01](tutorials/I01.md), [I02](tutorials/I02.md), [I03](tutorials/I03.md), [I04](tutorials/I04.md), [I05](tutorials/I05.md), [I06](tutorials/I06.md), [I07](tutorials/I07.md), [I08](tutorials/I08.md), [I09](tutorials/I09.md), [I10](tutorials/I10.md), [I11](tutorials/I11.md), [IG](tutorials/IG.md), then continue through [F01](tutorials/F01.md)–[F12](tutorials/F12.md), take [FG](tutorials/FG.md), and complete/sample [E01](tutorials/E01.md) through [E13](tutorials/E13.md) before [EG](tutorials/EG.md), with the LRN modules used at their mapped stages. To study systems analysis, start with [DFD01](tutorials/DFD01.md) and continue through [DFD05](tutorials/DFD05.md).
2. Read the objectives, prerequisites and practical demonstration.
3. Follow diagrams, complete the guided exercise and attempt the independent task.
4. Compare your results with the answer key and assessment rubric.

## Current and planned repository layout

**Present and planned files are labelled explicitly.** All learner tutorials are standalone Markdown files; there are no mandatory per-topic README folders.

~~~text
tutorials-/
├── README.md                    # Present: project entry point
├── tutorial graph.md            # Present: full curriculum map
├── TODO.md                      # Present: writing tracker
├── TUTORIAL_TEMPLATE.md         # Present: lesson authoring standard
├── tutorials/
│   ├── DFD01.md                 # Present: Level 1 DFD lesson
│   ├── DFD02.md                 # Present: Level 2 assessment DFD lesson
│   ├── DFD03.md                 # Present: balancing and dictionaries
│   ├── DFD04.md                 # Present: diagrams.net practical
│   ├── DFD05.md                 # Present: Mermaid Markdown practical
│   ├── Z01.md                   # Present: what technology means
│   ├── Z02.md                   # Present: identify device parts
│   ├── Z03.md                   # Present: startup and navigation
│   ├── Z04.md                   # Present: touch, type, click and scroll
│   ├── Z05.md                   # Present: apps, files and folders
│   ├── Z06.md                   # Present: safe recovery from mistakes
│   ├── ZG.md                    # Present: L0 observed skills gate
│   ├── I01.md                   # Present: files, folders and backups
│   ├── I02.md                   # Present: Wi-Fi, internet and mobile data
│   ├── I03.md                   # Present: browsers and useful searches
│   ├── I04.md                   # Present: accounts, MFA and passkeys
│   └── I05.md                   # Present: email, messaging and netiquette
└── assets/                      # Planned: optional supporting visuals/sample files
    └── diagrams/                # Planned: reusable images if necessary
~~~

Only create additional paths as their actual lesson content and support assets are authored.

## Tutorial format

Each lesson should follow a consistent structure:

| Section | What to include |
| --- | --- |
| Overview | What the tutorial covers and why it matters |
| Learning objectives | What learners should know or be able to build |
| Prerequisites | Background knowledge, software, versions, and accounts |
| Instructions | Numbered steps with working commands and explanations |
| Exercise | A practical task the learner can attempt |
| Verification | Expected output and how to confirm success |
| Troubleshooting | Common failures and ways to resolve them |
| References | Official documentation or further reading |

**Writing principles**

- Start with the simplest working example and introduce complexity gradually.
- Use language suitable for beginners; explain unfamiliar terms.
- Show commands in code blocks and identify where they should be run.
- Keep sample code and screenshots consistent with the instructions.
- Use placeholder credentials and environment variables. **Never commit real secrets.**
- Date or version instructions when tools and APIs are likely to change.
- Avoid claiming a tutorial has been tested unless it has been tested.

## Contributing

Contributions, corrections, and new tutorials are welcome.

1. Create a descriptive branch from `main`.
2. Add your lesson to its own folder under `tutorials/`.
3. Include a tutorial README and any required sample files.
4. Test commands and examples, and check that links work.
5. Open a pull request describing the changes and verification performed.

A formal contribution guide may be introduced as the project develops.

## Roadmap

- [x] Establish the project README and content standards.
- [x] Define beginner-first learning stages and 37 specialization tracks.
- [x] Map 206 named software-specific practice lessons and three learning-flow DFDs.
- [x] Add parallel soft-skills, learning strategies, media literacy, computer hardware and computer science pathways.
- [x] Author the five comprehensive Markdown DFD tutorials (DFD01–DFD05).
- [x] Author the DEV01–DEV05 reliability pathway and DSC01–DSC05 data science pathway with capstones.
- [ ] Validate the DEV/DSC labs on real learner setups and add trustworthy execution records.
- [ ] Run novice-teaching pilots of DFD01–DFD05, Z01–ZG and I01–IG, then refine confusing steps.
- [x] Establish practical exercises, worked diagrams and assessments in DFD01–DFD05.
- [ ] Add and verify real screenshots and other assets where helpful.
- [ ] Add automated validation where executable examples require it.
- [x] Organize planned paths into foundations, exploration and specializations.

## License

**No license is currently specified.** Do not assume permission to reuse, modify, or redistribute this repository's content until a license is published.

---

Maintained at [Simmyt3r/tutorials-](https://github.com/Simmyt3r/tutorials-).


### Education technology and instructional design (EDU)

The following 10 EDU files have been authored as Markdown lessons and practical labs. UX01 is now authored and linked as the UX foundation; EDU01 lists F08 and ACC02 as additional foundations. The written curriculum is **not yet validated with novice learners**; hosted software and accessibility tests remain pending.

- [EDU01: Learner needs and prerequisites](tutorials/EDU01.md)
- [EDU02: Lesson sequencing and cognitive load](tutorials/EDU02.md)
- [EDU03: Quizzes, performance tasks and feedback](tutorials/EDU03.md)
- [EDU04: Accessible delivery and learning analytics](tutorials/EDU04.md)
- [EDU05: Beginner pilots and revisions](tutorials/EDU05.md)
- [EDU-C: Education micro-course capstone](tutorials/EDU-C.md)
- [EDU-T01: Google Classroom](tutorials/EDU-T01.md)
- [EDU-T02: Moodle](tutorials/EDU-T02.md)
- [EDU-T03: H5P](tutorials/EDU-T03.md)
- [EDU-T04: OBS Studio](tutorials/EDU-T04.md)

**Financial technology sequence now authored:** FIN01–FIN05, FIN-C and FIN-T01–FIN-T04. Provider execution, security review and classroom validation remain separate release gates.


### Financial technology and digital payments (FIN)

**Ten authored Markdown tutorials**, built for safe, fictional transactions and test-mode tools. These are learning exercises, not bank or payments-provider services. Production deployment would require independent reconciliation, security, privacy, regulatory and operational reviews. **SDE05 and SEC01** have since been authored (not classroom-certified); foundational BUS04, DBE01, I04 and F06 may be used as interim bridges while those modules are developed.

- [FIN01: Payments, wallets and balanced ledgers](tutorials/FIN01.md)
- [FIN02: Payment initiation, webhooks and verification](tutorials/FIN02.md)
- [FIN03: Idempotency, reconciliation, refunds and disputes](tutorials/FIN03.md)
- [FIN04: Fraud, authorization and compliance limits](tutorials/FIN04.md)
- [FIN05: Sandbox and support failure testing](tutorials/FIN05.md)
- [FIN-C: Sandbox checkout and ledger capstone](tutorials/FIN-C.md)
- [FIN-T01: Provider test-mode practice](tutorials/FIN-T01.md)
- [FIN-T02: Executable SQLite double-entry ledger](tutorials/FIN-T02.md)
- [FIN-T03: Local mock verification API with curl/Postman](tutorials/FIN-T03.md)
- [FIN-T04: LibreOffice Calc statement reconciliation](tutorials/FIN-T04.md)

**Current status:** The GEO foundations, capstone and all eight GEO tool labs are authored and linked. The examples have not been independently classroom-tested or provider-certified; live spatial datasets, licensing, accessibility and field validation remain separate release gates.


### GIS, remote sensing and mapping (GEO)

Fifteen authored Markdown lessons, including all seven GEO core/capstone files and all eight practical software labs. Lessons use synthetic locations and worked examples, teach careful coordinate handling, explain CRS/area pitfalls, and require evidence/uncertainty notes. They have **not** been independently piloted with novice learners or executed in every named software environment.

- [GEO01: Map Basics, Coordinates and Scale](tutorials/GEO01.md)
- [GEO02: Responsible GPS and Accuracy](tutorials/GEO02.md)
- [GEO03: GIS Layers and QGIS Layouts](tutorials/GEO03.md)
- [GEO04: Buffers and Spatial Area](tutorials/GEO04.md)
- [GEO05: Sentinel-2 and NDVI Quality](tutorials/GEO05.md)
- [GEO06: Map Storytelling and Ethics](tutorials/GEO06.md)
- [GEO-C: Reproducible GIS Capstone](tutorials/GEO-C.md)
- [GEO-T01: OpenStreetMap Practice](tutorials/GEO-T01.md)
- [GEO-T02: Google Earth Pro Placemarks](tutorials/GEO-T02.md)
- [GEO-T03: QGIS CSV-to-Map Practical](tutorials/GEO-T03.md)

**GEO tool labs completed in Markdown:** [GEO-T04: QGIS Processing: Buffer, Dissolve and Clip](tutorials/GEO-T04.md) · [GEO-T05: Copernicus Browser: Sentinel-2 and NDVI](tutorials/GEO-T05.md) · [GEO-T06: QGIS Raster Calculator: Safe NDVI](tutorials/GEO-T06.md) · [GEO-T07: Earth Engine: First NDVI Script](tutorials/GEO-T07.md) · [GEO-T08: PostGIS: Spatial Distance Queries](tutorials/GEO-T08.md). Live spatial dataset validation, source licensing, accessibility and field verification remain distinct release gates.


### New in batch 25: Game design and civic technology

**GMD core and capstone (6 authored files):** [GMD01: Visual Assets, Frames and Layers](tutorials/GMD01.md) · [GMD02: Sprite Sheets and Frame-by-Frame Animation](tutorials/GMD02.md) · [GMD03: 3D Objects, Transforms and Lighting](tutorials/GMD03.md) · [GMD04: Game Interaction and Scoring](tutorials/GMD04.md) · [GMD05: Playtesting, Accessibility and Export](tutorials/GMD05.md) · [GMD-C: Learning Game Capstone](tutorials/GMD-C.md).

**GMD one-tool practical labs (5 authored files):** [GMD-T01: Pencil2D Animation Lab](tutorials/GMD-T01.md) · [GMD-T02: Blender Badge Lab](tutorials/GMD-T02.md) · [GMD-T03: Godot Button Quiz Lab](tutorials/GMD-T03.md) · [GMD-T04: Scratch Three-Round Game](tutorials/GMD-T04.md) · [GMD-T05: Unity 2D Scene Lab](tutorials/GMD-T05.md).

**GOV core and capstone (6 authored files):** [GOV01: Accessible Citizen Journeys](tutorials/GOV01.md) · [GOV02: Inclusive Forms and Eligibility](tutorials/GOV02.md) · [GOV03: Case Status, Roles and Audit](tutorials/GOV03.md) · [GOV04: Privacy and Grievances](tutorials/GOV04.md) · [GOV05: Service Metrics and Pilot Evaluation](tutorials/GOV05.md) · [GOV-C: Citizen-Service Capstone](tutorials/GOV-C.md).

**GOV software practice (2 authored files):** [GOV-T01: Penpot Service Prototype](tutorials/GOV-T01.md) · [GOV-T02: Google Forms Practice Intake](tutorials/GOV-T02.md).

**Graphic design pathway authored:** [GRA01](tutorials/GRA01.md)–[GRA05](tutorials/GRA05.md), [GRA-C](tutorials/GRA-C.md) and [GRA-T01](tutorials/GRA-T01.md)–[GRA-T06](tutorials/GRA-T06.md). Software execution, print proof and novice review remain pending.

**Repository inventory (historical batch):** 334 Markdown tutorial files under tutorials/ before the new RES/SDE/SEC batch, as of October 20, 2026, after 25 additional office, product-management, QA and research lessons. Authored content is **not equivalent to novice-tested or production-ready software**. Prerequisite bridges have since been updated: GRA03, OPS03, WEB02 and SDE02 all have standalone files. Written prerequisites do not imply learner mastery.


### Graphic design, UX/UI and digital media (25 new Markdown lessons)

**GRA remaining core and capstone (5):** [GRA02](tutorials/GRA02.md) · [GRA03](tutorials/GRA03.md) · [GRA04](tutorials/GRA04.md) · [GRA05](tutorials/GRA05.md) · [GRA-C](tutorials/GRA-C.md).

**GRA hands-on software (6):** [GRA-T01](tutorials/GRA-T01.md) · [GRA-T02](tutorials/GRA-T02.md) · [GRA-T03](tutorials/GRA-T03.md) · [GRA-T04](tutorials/GRA-T04.md) · [GRA-T05](tutorials/GRA-T05.md) · [GRA-T06](tutorials/GRA-T06.md). Paid Adobe software is optional; free GIMP/Inkscape/Krita alternatives provided.

**UX core and capstone (6):** [UX01](tutorials/UX01.md) · [UX02](tutorials/UX02.md) · [UX03](tutorials/UX03.md) · [UX04](tutorials/UX04.md) · [UX05](tutorials/UX05.md) · [UX-C](tutorials/UX-C.md).

**UX tool labs (4):** [UX-T01](tutorials/UX-T01.md) · [UX-T02](tutorials/UX-T02.md) · [UX-T03](tutorials/UX-T03.md) · [UX-T04](tutorials/UX-T04.md).

**MED pathway now authored:** [MED01](tutorials/MED01.md)–[MED05](tutorials/MED05.md), [MED-C](tutorials/MED-C.md) and [MED-T01](tutorials/MED-T01.md)–[MED-T05](tutorials/MED-T05.md). Independent recording/export and learner validation remain pending.

All 25 have a Mermaid process diagram with a text alternative, a sequenced practical, changed-data independent assignment, answer key, common errors, 30-point rubric and explicit author verification status. **Authored is not classroom-tested or evidence of actual application execution.**

**Follow-on status:** MED05, MED-C and MED-T01–MED-T05 were subsequently authored. Continue with further specialty-track quality review; check current files rather than relying on old roadmap notes.


### Media, marketing and machine-learning release: 25 new lessons

**Digital Media completed (7 newly authored):** [MED05: Publication and attribution](tutorials/MED05.md) · [MED-C: Video capstone](tutorials/MED-C.md) · [MED-T01: Phone camera](tutorials/MED-T01.md) · [MED-T02: Audacity](tutorials/MED-T02.md) · [MED-T03: Kdenlive / Shotcut](tutorials/MED-T03.md) · [MED-T04: OBS Studio](tutorials/MED-T04.md) · [MED-T05: DaVinci Resolve](tutorials/MED-T05.md). With MED01–MED04 previously authored, the six-module-and-capstone MED pathway and five tool labs are now written. Independent recording/export and learner validation remain pending.

**Digital Marketing completed (10 newly authored):** [MKT01: Audience needs](tutorials/MKT01.md) · [MKT02: Content planning](tutorials/MKT02.md) · [MKT03: Search discovery](tutorials/MKT03.md) · [MKT04: Funnel metrics](tutorials/MKT04.md) · [MKT05: Experiments and budgets](tutorials/MKT05.md) · [MKT-C: Marketing capstone](tutorials/MKT-C.md) · [MKT-T01: Canva](tutorials/MKT-T01.md) · [MKT-T02: Meta Business Suite](tutorials/MKT-T02.md) · [MKT-T03: Google Search Console](tutorials/MKT-T03.md) · [MKT-T04: Google Analytics 4](tutorials/MKT-T04.md). Uses only imaginary campaign records, explicitly distinguishes simulated metrics from published results, and does not require paid advertising.

**Machine Learning core completed (8 newly authored):** [MLE01: ML basics](tutorials/MLE01.md) · [MLE02: Splits and metrics](tutorials/MLE02.md) · [MLE03: Pipelines](tutorials/MLE03.md) · [MLE04: Model types and errors](tutorials/MLE04.md) · [MLE05: Drift and deployment](tutorials/MLE05.md) · [MLE-C: ML capstone](tutorials/MLE-C.md) · [MLE-T01: scikit-learn](tutorials/MLE-T01.md) · [MLE-T02: Orange Data Mining](tutorials/MLE-T02.md). The third Machine Learning tool, [MLE-T03 KNIME](tutorials/MLE-T03.md), has since been authored. [MLE-T01](tutorials/MLE-T01.md) includes a scikit-learn code example with a reproducible local execution record. The Orange GUI workflow was written but not independently run.

**Historical inventory at this release snapshot:** 284 files under tutorials/. Later commits expanded the tree to 561 authored Markdown tutorials. Across all snapshots, Markdown authorship remains separate from classroom validation, third-party UI version checks, legal compliance and deployment readiness.

**This batch is now authored:** RES02–RES05, RES-C, RES-T01–RES-T02; SDE01–SDE06, SDE-C, SDE-T01–SDE-T05; SEC01–SEC05 and SEC-C. See [TODO.md](TODO.md).


### New KNIME, mobile, networking and office administration lessons (25 files)

**KNIME (1):** [MLE-T03: KNIME Analytics Platform](tutorials/MLE-T03.md). Visual learner, predictor, partition and scorer with a 12-row fictional exercise.

**Mobile core and capstone (6):** [MOB01: Mobile users and platform choices](tutorials/MOB01.md) · [MOB02: Navigation and forms](tutorials/MOB02.md) · [MOB03: State, storage and APIs](tutorials/MOB03.md) · [MOB04: Offline and device testing](tutorials/MOB04.md) · [MOB05: Packaging and release](tutorials/MOB05.md) · [MOB-C: Mobile checklist capstone](tutorials/MOB-C.md). Focused on beginner device choices, accessible screens, local state, honest offline testing and release gating.

**Mobile tools (3):** [MOB-T01: Chrome DevTools PWA](tutorials/MOB-T01.md) · [MOB-T02: Capacitor](tutorials/MOB-T02.md) · [MOB-T03: Android Studio](tutorials/MOB-T03.md). Browser PWA inspection, Capacitor wrapping and Android Studio test environments.

**Networking core and capstone (6):** [NET01: IP, routers and DNS](tutorials/NET01.md) · [NET02: OS terminals and permissions](tutorials/NET02.md) · [NET03: Hosting and cloud costs](tutorials/NET03.md) · [NET04: Monitoring and backups](tutorials/NET04.md) · [NET05: Git and automation](tutorials/NET05.md) · [NET-C: Infrastructure capstone](tutorials/NET-C.md). Covers IP, DNS, server hosting, least privilege, backups, incident response and DevOps basics.

**Networking software labs (5):** [NET-T01: Network diagnostics](tutorials/NET-T01.md) · [NET-T02: Wireshark](tutorials/NET-T02.md) · [NET-T03: Linux terminal](tutorials/NET-T03.md) · [NET-T04: Docker](tutorials/NET-T04.md) · [NET-T05: Health checks and logs](tutorials/NET-T05.md). Wireshark capture requires network authorization; Docker examples bind to loopback on a practice device.

**Office operations pathway now authored:** [OPS01](tutorials/OPS01.md)–[OPS05](tutorials/OPS05.md), [OPS-C](tutorials/OPS-C.md) and [OPS-T01](tutorials/OPS-T01.md)–[OPS-T03](tutorials/OPS-T03.md). Named software execution and novice classroom validation remain pending.

**Repository inventory:** 309 authored Markdown tutorials in tutorials/. Internal lesson links, diagram presence and Markdown code-fence balance were checked for these 25 new files. Actual user/device/software execution and novice classroom tests remain largely pending.


### New office, product, quality assurance and research lessons (25 files)

**Office track completed (5 new):** [OPS05](tutorials/OPS05.md) · [OPS-C](tutorials/OPS-C.md) · [OPS-T01](tutorials/OPS-T01.md) · [OPS-T02](tutorials/OPS-T02.md) · [OPS-T03](tutorials/OPS-T03.md). Together with OPS01–OPS04, the full written office strand is now authored, including security, backup, financial controls, office software and a capstone.

**Product and project management (9 new):** [PM01](tutorials/PM01.md) · [PM02](tutorials/PM02.md) · [PM03](tutorials/PM03.md) · [PM04](tutorials/PM04.md) · [PM05](tutorials/PM05.md) · [PM-C](tutorials/PM-C.md) · [PM-T01](tutorials/PM-T01.md) · [PM-T02](tutorials/PM-T02.md) · [PM-T03](tutorials/PM-T03.md). Covers practical scope, measurable user outcomes, issue/risk logs, controlled release, Trello, GitHub Projects and Notion.

**Software quality assurance (10 new):** [QAE01](tutorials/QAE01.md) · [QAE02](tutorials/QAE02.md) · [QAE03](tutorials/QAE03.md) · [QAE04](tutorials/QAE04.md) · [QAE05](tutorials/QAE05.md) · [QAE-C](tutorials/QAE-C.md) · [QAE-T01](tutorials/QAE-T01.md) · [QAE-T02](tutorials/QAE-T02.md) · [QAE-T03](tutorials/QAE-T03.md) · [QAE-T04](tutorials/QAE-T04.md). Covers manual checks, defects, pytest, Playwright, spreadsheets and GitHub Issues. Two self-contained sample pytest snippets were executed in an isolated local environment using pytest 9.0.2: 3 and 4 cases respectively, **7 total passed**. Playwright and production/browser scenarios have not been run.

**Research Methods pathway now authored:** [RES01](tutorials/RES01.md)–[RES05](tutorials/RES05.md), [RES-C](tutorials/RES-C.md), [RES-T01](tutorials/RES-T01.md) and [RES-T02](tutorials/RES-T02.md). Research results in the exercises remain synthetic, not empirical.

**Inventory after office/QA batch:** 334 authored Markdown tutorials under tutorials/. That prior batch passed internal Markdown link checks, Mermaid diagram presence and balanced code fences. Classroom execution, independent accessibility testing and external account/tool versions remain pending.


### Reverse-order web development practicals: 10 new tutorials (October 20, 2026)

Following the last uncompleted checklist entries **from bottom to top**, newly authored 10 guided web-development tool labs: [WEB-T13: Vercel](tutorials/WEB-T13.md) · [WEB-T12: curl](tutorials/WEB-T12.md) · [WEB-T11: PostgreSQL (psql)](tutorials/WEB-T11.md) · [WEB-T10: PHP](tutorials/WEB-T10.md) · [WEB-T09: Flask](tutorials/WEB-T09.md) · [WEB-T08: Tailwind CSS](tutorials/WEB-T08.md) · [WEB-T07: React](tutorials/WEB-T07.md) · [WEB-T06: Vite](tutorials/WEB-T06.md) · [WEB-T05: Node.js and npm](tutorials/WEB-T05.md) · [WEB-T04: GitHub web interface](tutorials/WEB-T04.md).

These are complete **written** lessons with diagrams, text alternatives, step-by-step exercises, independently changed datasets, self-checks, troubleshooting, model answers, 30-point rubrics and no fabricated test results. For actual learners, the **learning order remains WEB01 → WEB06 → relevant tool labs**; reversing the writing queue must not reverse beginner prerequisites. Written tutorial count after this batch: **344** under `tutorials/`. Tool execution on individual computers, vendor UI/version verification and real novice review remain pending.

**Next reverse-order authoring (updated):** TWR-T03, TWR-T02, TWR-T01, TWR-C, TWR05–TWR01. Full checklist in [TODO](TODO.md).


### New research, engineering and cybersecurity tutorials (2026-10-20)

**Research (7):** [RES02](tutorials/RES02.md) · [RES03](tutorials/RES03.md) · [RES04](tutorials/RES04.md) · [RES05](tutorials/RES05.md) · [RES-C](tutorials/RES-C.md) · [RES-T01](tutorials/RES-T01.md) · [RES-T02](tutorials/RES-T02.md).

**Software Engineering (12):** [SDE01](tutorials/SDE01.md) · [SDE02](tutorials/SDE02.md) · [SDE03](tutorials/SDE03.md) · [SDE04](tutorials/SDE04.md) · [SDE05](tutorials/SDE05.md) · [SDE06](tutorials/SDE06.md) · [SDE-C](tutorials/SDE-C.md) · [SDE-T01](tutorials/SDE-T01.md) · [SDE-T02](tutorials/SDE-T02.md) · [SDE-T03](tutorials/SDE-T03.md) · [SDE-T04](tutorials/SDE-T04.md) · [SDE-T05](tutorials/SDE-T05.md).

**Cybersecurity foundations (6):** [SEC01](tutorials/SEC01.md) · [SEC02](tutorials/SEC02.md) · [SEC03](tutorials/SEC03.md) · [SEC04](tutorials/SEC04.md) · [SEC05](tutorials/SEC05.md) · [SEC-C](tutorials/SEC-C.md).

**Historical RES/SDE/SEC release inventory: 369 Markdown tutorials.** Each new file includes a labelled Mermaid diagram, a text alternative, 9+ guided actions, a checked example, changed-data independent assignment, solution notes, troubleshooting and a 30-point rubric. Security work is limited to authorized defensive exercises. These tutorials have **not** been verified by a novice pilot or actual named-tool tests; neither a written CI workflow nor a synthetic study is a live result. Upcoming top-to-bottom: SEC-T01–SEC-T04, then Technical Writing. The separate reverse-order WEB writing queue is retained below.


### Reverse-order Web Development completion (2026-10-20)

The ten remaining web lessons have now been authored as separate Markdown files:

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

**Historical WEB release inventory:** 379 tutorial Markdown files. Web core modules, capstone and all 13 Web tool labs now have authored files. The learner route is still **[WEB01](tutorials/WEB01.md) → [WEB02](tutorials/WEB02.md) → [WEB03](tutorials/WEB03.md) → [WEB04](tutorials/WEB04.md) → [WEB05](tutorials/WEB05.md) → [WEB06](tutorials/WEB06.md) → [WEB-C](tutorials/WEB-C.md)**, with hands-on tools introduced at appropriate competency levels. Authorship is not evidence of full live software verification or beginner classroom readiness. Next authoring queue: TWR-T03 onward.


### Top-to-bottom continuation: 27 new Markdown lessons (2026-10-20)

- **Cybersecurity practical labs (4):** [SEC-T01](tutorials/SEC-T01.md) · [SEC-T02](tutorials/SEC-T02.md) · [SEC-T03](tutorials/SEC-T03.md) · [SEC-T04](tutorials/SEC-T04.md).
- **Technical writing, capstone and software tools (9):** [TWR01](tutorials/TWR01.md) · [TWR02](tutorials/TWR02.md) · [TWR03](tutorials/TWR03.md) · [TWR04](tutorials/TWR04.md) · [TWR05](tutorials/TWR05.md) · [TWR-C](tutorials/TWR-C.md) · [TWR-T01](tutorials/TWR-T01.md) · [TWR-T02](tutorials/TWR-T02.md) · [TWR-T03](tutorials/TWR-T03.md).
- **Health informatics and synthetic EHR (6):** [HLT01](tutorials/HLT01.md) · [HLT02](tutorials/HLT02.md) · [HLT03](tutorials/HLT03.md) · [HLT04](tutorials/HLT04.md) · [HLT05](tutorials/HLT05.md) · [HLT-C](tutorials/HLT-C.md).
- **Computer hardware, support and safety (8):** [HWS01](tutorials/HWS01.md) · [HWS02](tutorials/HWS02.md) · [HWS03](tutorials/HWS03.md) · [HWS04](tutorials/HWS04.md) · [HWS05](tutorials/HWS05.md) · [HWS06](tutorials/HWS06.md) · [HWS07](tutorials/HWS07.md) · [HWS-C](tutorials/HWS-C.md).

**Current repository inventory:** 406 actual `.md` tutorial files under `tutorials/`. These are authored learning resources, not evidence of a classroom novice study, medical-device validation, security scan, professional hardware repair or named application acceptance test. **Next top-down content strand:** IOT01–IOT05 and IOT-C (low-voltage/simulation only), followed by additional missing specialization labs and teaching-quality review.


### Reverse-order soft-skills software tools: five practical labs (20 October 2026)

- [SFT-T12: OBS Studio: Record an Accessible Teaching Demonstration](tutorials/SFT-T12.md)
- [SFT-T11: Google Calendar: Plan a Realistic Week Without Overbooking](tutorials/SFT-T11.md)
- [SFT-T10: Shared Decision Log: Record Who Decided What and Why](tutorials/SFT-T10.md)
- [SFT-T09: Practice Customer Support: Triage a Fictional Inbox](tutorials/SFT-T09.md)
- [SFT-T08: Canva: Draw a Clear Team Communication Process](tutorials/SFT-T08.md)

These five written labs contain exact guided practice, text-described diagrams, changed-data assignments, answers, ethics/accessibility notes and rubrics. Actual vendor UI/tool operation and novice classroom review are pending. **Current Markdown tutorial inventory: 411.** The next authoring block is SFT-T07 through SFT-T01.


### Second reverse-order soft-skills tools release (20 October 2026)

- [SFT-T07: LibreOffice Calc: Track an Honest Team Budget](tutorials/SFT-T07.md)
- [SFT-T06: LibreOffice Impress: Make a Clear Three-Slide Briefing](tutorials/SFT-T06.md)
- [SFT-T05: Trello: Run a Small Team Task Board](tutorials/SFT-T05.md)
- [SFT-T04: Google Meet: Organize a Respectful Online Team Meeting](tutorials/SFT-T04.md)
- [SFT-T03: Google Docs: Give and Respond to Constructive Comments](tutorials/SFT-T03.md)

The repo now has **416 authored tutorial Markdown files**. SFT-T12 through SFT-T03 are written in the latest two batches, with software execution and independent novice usability checks still to be completed. The next bottom-to-top modules are SFT-T02 and SFT-T01.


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


### Reverse-order continuation: Soft Skills and Applied Mathematics (20 October 2026)

- [SFT-T02: Gmail: Write, Review and Safely Save a Professional Email Draft](tutorials/SFT-T02.md)
- [SFT-T01: Notes and Text Editors: Capture Decisions and Action Items](tutorials/SFT-T01.md)
- [MAT-T03: Jupyter and NumPy: Calculate and Verify a Numerical Model](tutorials/MAT-T03.md)
- [MAT-T02: Desmos: Explore Linear Functions and Graph Interpretation](tutorials/MAT-T02.md)
- [MAT-T01: GeoGebra: Construct and Check Geometry with a Dynamic Diagram](tutorials/MAT-T01.md)

All five are standalone written tutorials with worked examples and model answers. They do not assert actual operation of third-party software or novice classroom completion. **Actual Markdown file count: 446**. Next bottom-to-top modules: IOT-T03, IOT-T02, IOT-T01, ICT-T20 and ICT-T19.


### Reverse-order IoT simulator and IDE tutorials (2026-10-20)
- [IOT-T03: ESP32 in Wokwi: Simulate an LED Status Indicator](tutorials/IOT-T03.md)
- [IOT-T02: Arduino IDE: Verify a Blink Sketch and Read Compiler Feedback](tutorials/IOT-T02.md)
- [IOT-T01: Wokwi: Simulate an Arduino LED and Resistor Circuit](tutorials/IOT-T01.md)

Actual written tutorial-file inventory: 467. Code and safety instructions are **not** proof of operation on physical electronics or a real simulator. Next reverse-order nodes: ICT-T20, ICT-T19, and further ICT tool labs.


### Camera, gallery, storage and recovery lessons (20 October 2026)
- [ICT-T20: Android Camera and Gallery: Capture, Crop and Protect a Practice Photo](tutorials/ICT-T20.md)
- [ICT-T19: Device Storage and Backup: Copy, Restore and Verify Practice Files](tutorials/ICT-T19.md)

The current authored tutorial count is **476** Markdown lessons under tutorials/. These two ICT labs emphasize private-file handling, non-destructive restoration tests and device-specific uncertainty. Real learner/device execution remains outstanding. Next reverse-order module: ICT-T18.


### Top-to-bottom authoring release: 25 AI and blockchain labs (2026-10-20)

**Applied AI tools (18):** [AIA-T07](tutorials/AIA-T07.md) · [AIA-T08](tutorials/AIA-T08.md) · [AIA-T09](tutorials/AIA-T09.md) · [AIA-T10](tutorials/AIA-T10.md) · [AIA-T11](tutorials/AIA-T11.md) · [AIA-T12](tutorials/AIA-T12.md) · [AIA-T13](tutorials/AIA-T13.md) · [AIA-T14](tutorials/AIA-T14.md) · [AIA-T15](tutorials/AIA-T15.md) · [AIA-T16](tutorials/AIA-T16.md) · [AIA-T17](tutorials/AIA-T17.md) · [AIA-T18](tutorials/AIA-T18.md) · [AIA-T19](tutorials/AIA-T19.md) · [AIA-T20](tutorials/AIA-T20.md) · [AIA-T21](tutorials/AIA-T21.md) · [AIA-T22](tutorials/AIA-T22.md) · [AIA-T23](tutorials/AIA-T23.md) · [AIA-T24](tutorials/AIA-T24.md).

**AI Research / MLOps tools (6):** [AIR-T01](tutorials/AIR-T01.md) · [AIR-T02](tutorials/AIR-T02.md) · [AIR-T03](tutorials/AIR-T03.md) · [AIR-T04](tutorials/AIR-T04.md) · [AIR-T05](tutorials/AIR-T05.md) · [AIR-T06](tutorials/AIR-T06.md).

**Blockchain (1):** [BLC-T01](tutorials/BLC-T01.md).

**Verified current written inventory: 476 standalone Markdown tutorial files** in `tutorials/`. All 25 named lessons exist and are marked authored in TODO. Software operation, current vendor-version compatibility, classroom novice review, accessibility pilots, model training and security assessment remain separate, incomplete quality gates.

**Next top-to-bottom batch:** BLC-T02, BUS-T01–T04, CAR-T01–T03 and CSC practice labs, after checking the repository for other parallel commits.


### Reverse-order Everyday ICT practical release: ICT-T18 through ICT-T14 (20 October 2026)

- [ICT-T18: Password Managers and Multifactor Authentication: Protect a Practice Account](tutorials/ICT-T18.md)
- [ICT-T17: Google Calendar: Create Events, Reminders and a Conflict-Free Practice Week](tutorials/ICT-T17.md)
- [ICT-T16: Video Meetings: Join Safely, Use Captions and Record Accurate Notes](tutorials/ICT-T16.md)
- [ICT-T15: PDF Viewer and Print-to-PDF: Create, Open and Check a Document](tutorials/ICT-T15.md)
- [ICT-T14: Google Forms: Create a Privacy-Safe Practice Quiz and Review Responses](tutorials/ICT-T14.md)

The current actual authored lesson-file count is **494**. Detailed practicals include exact fictional outputs, safety controls, error recovery and transparent NOT RUN statuses. They do not assert actual account modifications or classroom novice reviews. **Next reverse-order files:** ICT-T13 through ICT-T09.


### ICT tools: Office documents, presentation and spreadsheets (20 October 2026)

- [ICT-T13: LibreOffice Impress: Build, Rehearse and Export an Accessible Presentation](tutorials/ICT-T13.md)
- [ICT-T12: Google Slides: Create and Share a Four-Slide Teaching Deck Safely](tutorials/ICT-T12.md)
- [ICT-T11: LibreOffice Calc: Make and Verify a Mini-Shop Sales Sheet](tutorials/ICT-T11.md)
- [ICT-T10: Google Sheets: Enter Data, Calculate Totals and Share Read-Only](tutorials/ICT-T10.md)
- [ICT-T09: LibreOffice Writer: Create a Structured Two-Page Practice Report](tutorials/ICT-T09.md)

**Current Markdown lesson files:** 499. The full ICT-T18→ICT-T09 reverse-order block is written; every new file includes an expected output, software steps, error recovery and an independent task. Named-tool execution and novice pilot evidence remain pending. Next writing block: ICT-T08 through ICT-T04.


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


### Reverse-order ICT labs: Docs, Drive, email, browsers and typing (20 October 2026)

- [ICT-T08: Google Docs: Write, Review and Share a Beginner-Friendly Notice](tutorials/ICT-T08.md)
- [ICT-T07: Google Drive: Organize, Find and Restrict Access to Practice Files](tutorials/ICT-T07.md)
- [ICT-T06: Gmail: Compose, Attach and Review a Safe Practice Draft](tutorials/ICT-T06.md)
- [ICT-T05: Chrome or Firefox: Use Tabs, Addresses and Reliable Search](tutorials/ICT-T05.md)
- [ICT-T04: Android Keyboard and Windows Notepad: Type, Correct and Save Practice Text](tutorials/ICT-T04.md)

**Actual authored Markdown lesson count:** 516. Each new guide includes a complete safe example, realistic numbered tool steps, diagram and accessible description, independent task, model answer, troubleshooting and test rubric. No real Google account, browser, device, or novice student was operated/observed by the authoring pass. Next bottom-to-top batch: ICT-T03→ICT-T01, HWS-T06→HWS-T05.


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


### Complete beginner ICT tool-manual collection (2026-10-20)



All **ICT-T01 through ICT-T20** have standalone Markdown lessons. 0 other already-existing one-tool documents on main were linked into the authoring checklist rather than rewritten. Actual tutorial-file count: **541**. Remaining un-authored checklist items: none identified. Independent software operation, beginner pilots and specialist verification remain outstanding.


### Quality gate: structural checks and an actual beginner pilot protocol (20 October 2026)

- [Read-only curriculum integrity auditor](scripts/check_tutorial_integrity.py), with [offline unit tests](tests/test_tutorial_integrity.py) and [diagnostic GitHub workflow](.github/workflows/tutorial-integrity.yml).
- [ICT-T01–ICT-T20 beginner pilot and lesson sign-off plan](docs/ICT_BEGINNER_PILOT.md), with per-tool observations, privacy safeguards, assisted-vs-independent results, evidence records and retesting.

**Current authored content inventory:** 541 tutorial Markdown files. The quality artifacts are supporting resources and do not count as new tutorial lessons. CI workflow execution, initial repository-wide link report, actual tool operations and human novice pilots have **not yet been verified** by this commit. A passing unit test is not a passing classroom practical.


### Android micro-lessons: six smaller steps before other ICT tools

[ICT-T01.1](tutorials/ICT-T01.1.md) → [ICT-T01.2](tutorials/ICT-T01.2.md) → [ICT-T01.3](tutorials/ICT-T01.3.md) → [ICT-T01.4](tutorials/ICT-T01.4.md) → [ICT-T01.5](tutorials/ICT-T01.5.md) → [ICT-T01.6](tutorials/ICT-T01.6.md).

These are six existing Markdown lessons that have now been linked in the TODO source of truth; they were not newly written here. Learners can practice Home, navigation, Quick Settings, safe brightness, privacy-aware notifications and independent recovery before progressing. No learner/device pilot has been run.


### First structural QA baseline (20 October 2026)

The automated pilot integrity workflow found three apparent broken links that were Markdown syntax exercises rather than real file dependencies. Source examples are now labelled as literal code, and the structural checker ignores code spans. Its checklist parser now supports six additional ICT-T01.1–ICT-T01.6 micro-lessons. Structural errors are a **blocking CI failure**; editorial answer/assessment warnings are reported for human review. A green structural job does not establish that 541 lessons are pedagogically or operationally validated.


### New zero-to-tool micro-lessons (20) · 21 October 2026

**Spreadsheets:** [ICT-T10.1](tutorials/ICT-T10.1.md) → [ICT-T10.2](tutorials/ICT-T10.2.md) → [ICT-T10.3](tutorials/ICT-T10.3.md) → [ICT-T10.4](tutorials/ICT-T10.4.md) → [ICT-T10.5](tutorials/ICT-T10.5.md) → [ICT-T10.6](tutorials/ICT-T10.6.md) → [ICT-T10-G](tutorials/ICT-T10-G.md). First cells to an independently verified fictional budget.

**AI assistants:** [AIA-T01.1](tutorials/AIA-T01.1.md) → [AIA-T01.2](tutorials/AIA-T01.2.md) → [AIA-T01.3](tutorials/AIA-T01.3.md) → [AIA-T01.4](tutorials/AIA-T01.4.md) → [AIA-T01.5](tutorials/AIA-T01.5.md) → [AIA-T01.6](tutorials/AIA-T01.6.md) → [AIA-T01-G](tutorials/AIA-T01-G.md). Safe prompts, independent practice, verification and AI literacy gate.

**QGIS:** [GEO-T03.1](tutorials/GEO-T03.1.md) → [GEO-T03.2](tutorials/GEO-T03.2.md) → [GEO-T03.3](tutorials/GEO-T03.3.md) → [GEO-T03.4](tutorials/GEO-T03.4.md) → [GEO-T03.5](tutorials/GEO-T03.5.md) → [GEO-T03-G](tutorials/GEO-T03-G.md). Interface, fake CSV coordinates, symbology, portable source, PDF and independent map gate.

**QA controls:** [Curriculum-node audit](scripts/audit_curriculum_nodes.py) · [Node-audit tests](tests/test_curriculum_nodes.py) · [Manifest generator](scripts/build_curriculum_manifest.py) · [Manifest regression tests](tests/test_curriculum_manifest.py) · [Screenshot, licence and practice-data policy](docs/CONTENT_RIGHTS_AND_PRACTICE_DATA_POLICY.md) · [Editorial warning triage](docs/EDITORIAL_WARNING_REVIEW_2026-10-21.md) · [34-item release backlog](docs/QA_TASKS_2026-10-21.md) · [Assessment evidence template](docs/ASSESSMENT_EVIDENCE_TEMPLATE.md) · [Manuscript inventory snapshot](curriculum/manifest_snapshot_2026-10-21.json) · [Latest successful CI run](https://github.com/Simmyt3r/tutorials-/actions/runs/39783801142).

**Release boundary:** New guides and structural checks are authored; most named-software execution, diagram-rendering/accessibility and novice pilots remain pending. A checked manuscript is not a certified course.

</details>

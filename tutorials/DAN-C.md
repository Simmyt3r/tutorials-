# DAN-C: Data Analysis and BI Capstone — Produce a Documented Analysis with Actionable Findings

**Module ID:** DAN-C  
**Field:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** DAN01–DAN06. Complete and demonstrate the outcomes of all six lessons before attempting this assessment.  
**Assessment type:** Reproducible analysis package + decision brief  
**Estimated time:** 6–12 hours  
**Outcome:** Answer a defined decision question using a documented dataset, reproducible cleaning, descriptive analysis, SQL or relational querying where relevant, honest visualizations and actionable recommendations with limitations  
**Tools:** Spreadsheet plus SQL/database or another approved reproducible analysis route  
**Safety/ethics:** Use open, synthetic or authorized data. Minimize personal information and never invent missing values or causal conclusions.  
**Status:** Complete written capstone specification; Written prerequisite lessons are available; live learner/stakeholder validation remains pending  
**Reviewed:** 28 October 2026

> The capstone is not 'make a dashboard.' The dashboard is evidence packaging. The actual job is answering a defensible question.

## 1. Choose a decision question

Examples:

- Which services create the most delays, and where should process improvement start?
- Which training sessions have the lowest attendance rates, and what patterns deserve further investigation?
- Which product categories have declining sales while contribution remains positive?
- Which support issue categories are growing fastest relative to request volume?

State the intended decision-maker and what action the analysis may inform.

## 1a. Self-contained starting pack and acceptance checks

For an offline route, use the four invented service-week records in [DAN03](DAN03.md), its cohort definitions and the reproducible numeric route in [DAN06](DAN06.md). Question: which service should receive a complaint-process review, and what completion pattern warrants follow-up? The source is synthetic practice data, not evidence about actual campus services. It has no personal identifiers. Preserve the exact raw file and record its hash.

This clean four-row starting pack is intentionally small. To demonstrate cleaning skills, make a separately labelled synthetic raw variant with (1) one exact duplicate row and (2) one blank completed value. Retain a sidecar correction note giving the original completed value and why it is authoritative **for this invented exercise only**. Deduplicate by service-week; log and repair the blank only from that note. Never apply the expected totals as a reason to invent a repair. The variant has five rows; the corrected clean table has four. If no trustworthy correction exists, retain the unknown and mark the relevant completion result unavailable.

Acceptance checks after the documented correction: 360 requests, 312 completed, 17 complaint-bearing requests; overall completion 86.67%, complaint rate 4.72%; service request totals 300 and 60; weekly completion rates 88.33% and 85.83%. Use the three chart specifications in DAN03 and retain source tables. Investigate the contradiction between complaint counts (Print higher) and rates (Scan higher). Demonstrate one changed-input failure using DAN06's duplicate check; copying a successful output is insufficient reproduction evidence.

For this flat aggregate dataset SQL is optional: explain why it adds no necessary relationship evidence. A relational extension can instead use [DAN05](DAN05.md), but keep its separate order dataset and totals clearly labelled. Do not join unrelated service aggregates to order rows to make the project appear relational. A more advanced independent route should replace the starting pack with at least 20 documented synthetic or authorized records, declare new expected checks and recalculate every conclusion; do not claim those records are observed when invented.

Minimum decision brief: three findings supported by numbers, a plausible alternative explanation for each major interpretation, two actions with a risk and next metric, and explicit scope limitations. Have a peer follow the README without verbal hints. Record whether that handoff occurred; editorial checks cannot substitute for learner/stakeholder validation. The original 100-point rubric and all critical conditions below still apply; a copied reference program alone does not pass the capstone.

## 2. Data documentation

Required:

- source and allowed use;
- unit of observation;
- variable/data dictionary;
- date/scope;
- missing-value policy;
- duplicate policy;
- sensitive-data handling;
- known coverage/bias limitations.

## 3. Reproducible workflow

~~~mermaid
flowchart TD
    Q[Decision question] --> Raw[Preserved raw data]
    Raw --> Clean[Documented cleaning]
    Clean --> Explore[Summaries and checks]
    Explore --> Query[Relational/SQL analysis where relevant]
    Query --> Visual[Charts/dashboard]
    Visual --> Recommend[Findings recommendations limitations]
~~~

**Text alternative:** Begin with the decision question and preserved raw data, document the cleaning, check summaries, query relational data where relevant, create honest visualizations, then write findings, recommendations and limitations.

## 4. Required analysis evidence

Include:

- preserved raw data;
- cleaned dataset;
- change log;
- formulas or reproducible transformations;
- quality checks;
- descriptive statistics;
- at least three meaningful charts;
- at least one denominator/rate where raw counts would mislead;
- SQL/relational query evidence when the dataset is relational;
- one surprising or contradictory result investigated rather than hidden.

## 5. Findings versus interpretation

Every major conclusion should include:

1. **Observed evidence:** what the data directly shows.
2. **Interpretation:** what it may mean.
3. **Alternative explanation:** another plausible reason.
4. **Limitation:** what the data cannot establish.
5. **Action:** what decision or next evidence-gathering step is justified.

## 6. Dashboard / communication

The dashboard or report should:

- identify audience and purpose;
- use a small set of decision-relevant indicators;
- label units and denominators;
- use accessible color/structure;
- provide tables or text summaries for charts;
- avoid hidden filters and misleading scales.

## 7. Verification loop

~~~mermaid
flowchart TD
    Result[Analysis result] --> Recalc[Independent total or query check]
    Recalc --> Consistent{Consistent?}
    Consistent -->|No| Trace[Trace cleaning formula query or filter]
    Trace --> Fix[Correct and rerun]
    Fix --> Recalc
    Consistent -->|Yes| Review[Review assumptions bias and limitations]
    Review --> Publish[Publish decision brief and reproducible package]
~~~

**Text alternative:** Independently verify key totals or queries. If results disagree, trace cleaning, formulas, queries or filters and rerun. When consistent, review assumptions and limitations before publishing the decision brief.

## 8. Required deliverables

- Decision question and audience
- Raw dataset and source note
- Data dictionary
- Cleaned dataset
- Change log
- Quality report
- Analysis formulas/scripts/queries
- Summary statistics
- Dashboard or report
- Three to five findings
- Recommendations
- Alternative explanations/limitations
- Reproduction instructions

## 9. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Question and scope | 10 |
| Data documentation and ethics | 15 |
| Cleaning and quality controls | 15 |
| Analysis correctness | 20 |
| Visualizations/dashboard | 15 |
| Verification/reproducibility | 10 |
| Findings, limitations and recommendations | 15 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with all critical conditions passed.

## 10. Critical conditions

Do not pass if the learner:

- fabricates missing values, records or results;
- knowingly uses a misleading visualization;
- changes filters silently to support a preferred conclusion;
- states causal conclusions unsupported by the study/data;
- exposes unnecessary sensitive personal data;
- cannot reproduce or explain key totals/findings.

## 11. Completion

**Previous required modules:** [DAN01](DAN01.md) → [DAN02](DAN02.md) → [DAN03](DAN03.md) → [DAN04](DAN04.md) → [DAN05](DAN05.md) → [DAN06](DAN06.md)  
**Next:** Data science, business intelligence, domain analytics or advanced reporting practice  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written DAN capstone specification with question-first analysis, reproducible cleaning, verification, honest visualization, decision recommendations and a 100-point rubric. Live learner/stakeholder validation remains pending.


**Verification record (28 October 2026):** Local checks reproduced the supplied attendance/café totals, queue statistics, all six SQLite query results and the two wrong-grain examples. The DAN06 Python route reproduced its summary on repeated runs, preserved input and rejected a duplicate service-week. Markdown fences were checked. These checks do not establish spreadsheet application behavior, chart accessibility or successful independent learner/stakeholder use; those remain pending.

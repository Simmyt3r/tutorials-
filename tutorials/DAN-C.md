# DAN-C: Data Analysis and BI Capstone — Produce a Documented Analysis with Actionable Findings

**Module ID:** DAN-C  
**Field:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** DAN01–DAN06. DAN04–DAN06 remain required before this capstone can be taken.  
**Assessment type:** Reproducible analysis package + decision brief  
**Estimated time:** 6–12 hours  
**Outcome:** Answer a defined decision question using a documented dataset, reproducible cleaning, descriptive analysis, SQL or relational querying where relevant, honest visualizations and actionable recommendations with limitations  
**Tools:** Spreadsheet plus SQL/database or another approved reproducible analysis route  
**Safety/ethics:** Use open, synthetic or authorized data. Minimize personal information and never invent missing values or causal conclusions.  
**Status:** Complete written capstone specification; DAN04–DAN06 and live learner/stakeholder validation remain pending prerequisites  
**Reviewed:** 19 October 2026

> The capstone is not 'make a dashboard.' The dashboard is evidence packaging. The actual job is answering a defensible question.

## 1. Choose a decision question

Examples:

- Which services create the most delays, and where should process improvement start?
- Which training sessions have the lowest attendance rates, and what patterns deserve further investigation?
- Which product categories have declining sales while contribution remains positive?
- Which support issue categories are growing fastest relative to request volume?

State the intended decision-maker and what action the analysis may inform.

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
flowchart LR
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
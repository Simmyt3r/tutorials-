# DAN01: Good Questions, Data Collection, Quality and Ethics

**Module ID:** DAN01  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [E03](E03.md), [F04](F04.md) and [DCL06](DCL06.md)  
**Outcome:** Turn a vague business or community question into a measurable analysis question and create a data-quality/ethics plan before calculation begins.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper, spreadsheet or simple table; synthetic dataset supplied in the lesson.  
**Safety/ethics:** Use synthetic or properly authorized data. Minimize personal data and never infer sensitive traits without a legitimate, ethical basis.  
**Status:** Complete written tutorial; live learner validation remains pending  
**Reviewed:** 28 October 2026

> Analysis usually goes wrong before the chart. Someone asked a vague question, collected the wrong fields and then expected arithmetic to perform a rescue operation.

## 1. Why this matters

Useful analysis starts with a decision question, not a dashboard. Data collection, definitions, missingness, duplicates, bias and privacy shape what conclusions can honestly be drawn.

## 2. Learning objectives

1. Write a measurable analysis question.
2. Define unit of observation and variables.
3. Distinguish primary/secondary data.
4. Identify quality dimensions.
5. Create missing/duplicate/invalid-value rules.
6. Evaluate privacy, consent and bias risks.

## 3. Core model

~~~mermaid
flowchart TD
    Q[Question or requirement] --> D[Data or design evidence]
    D --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate limits and next action]
~~~

**Text alternative:** Start from a clear question or requirement, gather data or design evidence, choose a method, produce an output, verify it, then communicate the limitations and next action.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Analysis question | Specific question the data may help answer. |
| Unit of observation | What one row/record represents. |
| Variable | Measured or recorded characteristic. |
| Missing value | Required/possible value absent or unknown. |
| Duplicate | Repeated record representing the same underlying observation. |
| Bias | Systematic distortion from collection, coverage, measurement or analysis. |

## 5. Core ideas

### 1. Question first

How can we reduce missed training sessions? is stronger than Analyze attendance.

### 2. Unit of observation

One row might be one student-session, one order or one daily shop total. Ambiguity breaks summaries.

### 3. Definitions

Revenue, active user, attendance and completion need explicit definitions.

### 4. Quality

Check completeness, validity, consistency, uniqueness, timeliness and plausible ranges.

### 5. Missingness

Missing is not automatically zero; document why it may be absent and how it will be handled.

### 6. Ethics

Collect the least data needed, protect identities and consider who is missing from the dataset before generalizing.

## 6. Guided activity: design an attendance analysis

1. Start with vague question: Why are learners missing sessions?.
2. Rewrite it as: Which scheduled sessions had the highest absence rate over the last four weeks, and what recorded factors are associated with absence?.
3. Define one row as one learner-session.
4. List fields: anonymous learner ID, session ID, date, scheduled, attended, notice channel.
5. Mark which are necessary/optional.
6. Create rules for missing attended status and duplicate learner-session rows.
7. Identify one sampling/coverage bias.
8. Write what the data cannot establish causally.

### Supplied attendance fixture and decision contract

All records below are invented. Save as `attendance.csv`; one row represents one learner-session, keyed by `(learner_id,session_id)`. Dates use year-month-day. `scheduled=1` means invited; blank `attended` means unknown, not absent. IDs are synthetic labels, not anonymization guidance for real student records.

```csv
learner_id,session_id,date,scheduled,attended,notice_channel
L01,S01,2026-10-05,1,1,SMS
L02,S01,2026-10-05,1,0,SMS
L03,S01,2026-10-05,1,,Email
L01,S02,2026-10-12,1,1,SMS
L02,S02,2026-10-12,1,1,Email
L03,S02,2026-10-12,1,0,Email
L03,S02,2026-10-12,1,0,Email
```

Decision-maker: training coordinator. Question: which of these two sessions warrants an attendance follow-up? This fixture covers two sessions, so narrow the four-week question in step 2 to these dates. Channel is optional exploratory context; it does not establish a cause. All other columns define identity, scope or attendance status.

Rules: require nonblank keys, valid dates and scheduled/attended values in `{0,1}` (attended may be blank). Keep raw bytes. Collapse the final exact duplicate once and log its source line; conflicting duplicate statuses must be quarantined for clarification rather than arbitrarily choosing a winner. After deduplication there are six invitations, three confirmed attendances, two confirmed absences and one unknown.

| Session | Invited | Attended | Confirmed absent | Unknown | Absence among known statuses |
| --- | ---: | ---: | ---: | ---: | ---: |
| S01 | 3 | 1 | 1 | 1 | 1/2 = 50% |
| S02 | 3 | 2 | 1 | 0 | 1/3 = 33.33% |

S01's confirmed-absence share of all invitations is 1/3; its true absence share could be 1/3–2/3 depending on the unknown. Do not rank sessions confidently using different missingness. First resolve the unknown status. A pilot collection plan would record status consistently after each session, restrict access, set a deletion date and explain the purpose to participants. This small invited group excludes people never invited and cannot establish why anyone missed a session.

### Expected evidence

The learner defines a reproducible unit, fields and quality rules and does not claim causes from simple associations.

## 7. Repeat with different data or assumptions

Design a digital-café sales or farm-visit dataset.

## 8. Independent task: analysis-question and data-quality plan

Choose a low-risk question and design the dataset/quality/ethics plan needed to answer it.

### Deliverables
- Decision/analysis question.
- Unit of observation.
- Variable dictionary.
- Collection/source plan.
- Quality rules.
- Missing/duplicate policy.
- Privacy/bias note.
- Limits.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Accurate, ethical and useful?}
    Good -->|Yes| Record[Record evidence and limitations]
    Good -->|No| Diagnose[Identify data, method or communication problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
~~~

**Text alternative:** Inspect the result. If it is inaccurate, unethical or not useful, identify whether the problem comes from the data, method or communication, correct one justified issue and re-check.

## 10. Model answer / checking guidance

A strong plan may conclude the available data cannot answer the question yet and identifies what new evidence would be required.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Dashboard before question | Define decision first. |
| Missing = 0 | Distinguish unknown from zero. |
| Duplicate deletion without definition | Identify duplicate meaning. |
| Association called cause | State limits. |
| Collecting names because available | Minimize. |

## 12. Accessibility and low-resource alternatives

Data dictionaries can be spoken or represented with cards. Use anonymized/synthetic examples and accessible tables.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Question | 5 |
| Unit/variables | 5 |
| Collection/source | 5 |
| Quality rules | 5 |
| Missing/duplicates | 5 |
| Ethics/bias | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner fabricates missing data, treats missing as zero without justification, or collects unnecessary sensitive personal data.

## 14. Quick review
1. What is a unit of observation?
2. Why define variables?
3. Is missing the same as zero?
4. What is a duplicate?
5. What is bias?
6. Why start with the decision question?

### Review answer key

One row is the unit of observation (here, a learner-session). Variable definitions make records comparable. Missing means unknown, not zero. A duplicate repeats the same defined observation; conflicting repeats require investigation. Bias systematically distorts coverage or measurement. The decision question determines which data is needed.

## 15. Next step

**Previous / related:** [E03: Data Analysis Sampler](E03.md)  
**Next:** [DAN02: Spreadsheet Formulas, Cleaning, Filtering and Pivots](DAN02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner validation remains pending.


**Verification record (28 October 2026):** Local checks reproduced the supplied attendance/café totals, queue statistics, all six SQLite query results and the two wrong-grain examples. The DAN06 Python route reproduced its summary on repeated runs, preserved input and rejected a duplicate service-week. Markdown fences were checked. These checks do not establish spreadsheet application behavior, chart accessibility or successful independent learner/stakeholder use; those remain pending.

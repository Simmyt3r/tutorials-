# DAN05: SQL Basics and Relational Data

**Module ID:** DAN05  
**Field / stage:** DAN · Data Analysis and Business Intelligence  
**Prerequisites:** [DAN04](DAN04.md), [DAN02](DAN02.md) and basic table concepts  
**Outcome:** Query invented relational data using SELECT, WHERE, GROUP BY and JOIN, then verify results against known totals.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** SQLite, PostgreSQL sandbox, browser SQL playground or paper query simulation.  
**Safety/ethics:** Use local/synthetic practice data only. No production credentials or destructive queries on real databases.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> SQL is very good at answering exactly the question you wrote, including the wrong question.

## 1. Why this matters

Relational data stores connected entities in separate tables. Analysts need enough SQL to retrieve, filter, aggregate and join data while understanding how keys and duplicates affect results.

## 2. Learning objectives

1. Explain tables, rows, columns and keys.
2. Write basic SELECT/WHERE queries.
3. Aggregate using COUNT/SUM/AVG carefully.
4. Group results.
5. Join related tables.
6. Detect duplicate amplification and verify totals.

## 3. Core model

~~~mermaid
flowchart LR
    Q[Question or requirement] --> E[Evidence and assumptions]
    E --> M[Method]
    M --> O[Output]
    O --> V[Verify]
    V --> C[Communicate result and limits]
~~~

**Text alternative:** Start with a clear question or requirement, identify evidence and assumptions, choose a method, produce an output, verify it, then communicate the result and its limitations.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Primary key | Column(s) uniquely identifying a row. |
| Foreign key | Column referencing a key in another table. |
| SELECT | Choose columns/expressions to return. |
| WHERE | Filter rows before aggregation. |
| GROUP BY | Form groups for aggregate calculations. |
| JOIN | Combine related rows across tables. |

## 5. Core ideas

### 1. Relational design

Customers, orders and payments can be separate tables connected by stable keys.

### 2. Filtering

WHERE should reflect the question's date/status/category definitions explicitly.

### 3. Aggregates

COUNT(*) counts rows; COUNT(column) may ignore nulls; define what is being counted.

### 4. Grouping

Group by the dimension actually being compared.

### 5. Joins

One-to-many joins can repeat parent values; know the relationship cardinality.

### 6. Verification

Check row counts and one simple total before trusting a complex query.

## 6. Guided activity: query fictional orders and customers

1. Inspect Customers(customer_id,name) and Orders(order_id,customer_id,status,amount).
2. Select all completed orders.
3. Count completed orders.
4. Sum completed amount.
5. Group amount by customer_id.
6. Join customer names.
7. Add a second one-to-many table such as OrderItems and observe how naive joins can duplicate order totals.
8. Fix the aggregation by querying at the correct grain.
9. Verify one customer's total manually.

### Expected evidence

The learner gets the correct grouped totals and can explain why joining order rows to multiple item rows may multiply an order amount.

## 7. Repeat with different data or assumptions

Use students/courses/enrolments or farms/visits tables.

## 8. Independent task: relational analysis query pack

Answer six questions against a small synthetic relational dataset, including two joins and two grouped summaries.

### Deliverables
- Schema/key explanation.
- Six SQL queries or precise pseudocode.
- Result tables.
- Join-cardinality note.
- Manual verification.
- One null/duplicate caveat.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Start[Inspect result] --> Good{Evidence supports it?}
    Good -->|Yes| Limits[Check scope assumptions and limits]
    Good -->|No| Diagnose[Find data method logic or query problem]
    Diagnose --> Fix[Correct one justified issue]
    Fix --> Retry[Re-run and re-check]
    Retry --> Good
    Limits --> Record[Record result and next action]
~~~

**Text alternative:** Inspect the result. If evidence does not support it, locate the data, method, logic or query problem, correct one justified issue and rerun. If it is supported, still check assumptions and limits before recording the result.

## 10. Model answer / checking guidance

A strong query pack states the row grain and independently checks totals after joins.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| COUNT(column) assumed same as COUNT(*) | Check null behavior. |
| Join condition omitted | Use keys. |
| Parent amount summed after one-to-many join | Aggregate at correct grain. |
| SELECT * everywhere | Choose relevant columns. |
| Production DELETE/UPDATE used for practice | Stay read-only/sandbox. |

## 12. Accessibility and low-resource alternatives

Paper SQL and precomputed result tables are valid when database software is unavailable. Screen-reader-friendly text tables should accompany visual schemas.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Relational concepts | 5 |
| Filtering | 5 |
| Aggregates | 5 |
| Grouping | 5 |
| Joins/cardinality | 5 |
| Verification | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner cannot explain key relationships or reports duplicated join totals without checking them.

## 14. Quick review
1. What is a primary key?
2. What is a foreign key?
3. What does WHERE do?
4. What does GROUP BY do?
5. Why can joins duplicate values?
6. Why verify totals manually?

## 15. Next step

**Previous / related:** [DAN04: Descriptive Statistics, Sampling and Misleading Comparisons](DAN04.md)  
**Next:** [DAN06: Reproducible Reporting and Business Recommendations](DAN06.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
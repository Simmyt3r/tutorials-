# DBE01: Entities, Tables, Primary Keys, Relationships and Normalization

**Module ID:** DBE01  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DAN05](DAN05.md) and SDE03 or equivalent database foundations  
**Outcome:** Design a small relational schema from a messy flat record, assign keys and relationships, and normalize obvious repeated data without overcomplicating the model.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper ER diagram, diagrams.net or SQL schema notes.  
**Safety/ethics:** Use invented data only; no real personal records.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A table with forty columns called everything usually contains several smaller tables trying to escape.

## 1. Why this matters

Database design starts by identifying entities, stable identifiers and relationships. Normalization reduces duplicated facts and update anomalies while preserving a model people can still understand.

## 2. Learning objectives

1. Identify entities and attributes.
2. Choose primary keys.
3. Model one-to-many and many-to-many relationships.
4. Use foreign keys.
5. Explain update/insert/delete anomalies.
6. Normalize a small flat table to a sensible structure.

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
| Entity | Thing the system stores information about. |
| Attribute | Property of an entity. |
| Primary key | Value(s) uniquely identifying a row. |
| Foreign key | Reference to a row in another table. |
| Junction table | Table representing many-to-many relationships. |
| Normalization | Organizing data to reduce inappropriate redundancy/dependencies. |

## 5. Core ideas

### 1. Entities

Customer, order and product are different concepts even if initially typed into one spreadsheet.

### 2. Stable keys

Names/emails can change or collide; use stable identifiers appropriate to the domain.

### 3. Relationships

One customer can have many orders; one order can contain many products through order items.

### 4. Anomalies

Repeated customer address in every order can create inconsistent updates.

### 5. Normalization

Separate facts that belong to different entities; beginner work can reason through first/second/third normal-form ideas without ritual memorization.

### 6. Pragmatism

Normalization is a design tool, not a contest to create maximum table count.

## 6. Guided activity: normalize a fictional shop order sheet

1. Inspect a flat table containing OrderID, OrderDate, CustomerName, CustomerPhone, Product1, Qty1, Product2, Qty2.
2. Identify Customer, Order, Product and OrderItem entities.
3. Choose surrogate or stable keys.
4. Draw one-to-many Customer→Order.
5. Draw many-to-many Order↔Product resolved through OrderItem.
6. Move repeated customer/product facts to their own tables.
7. State one update anomaly fixed by the design.
8. Write one denormalization you would not add yet and why.

### Expected evidence

The schema separates entity facts cleanly and the learner can explain each relationship/key.

## 7. Repeat with different data or assumptions

Normalize a school enrolment or clinic appointment dataset using fictional data.

## 8. Independent task: relational schema design

Convert one messy 12–20-column synthetic flat dataset into a clear relational schema with keys and relationships.

### Deliverables
- Entity list.
- Attributes.
- Primary keys.
- Foreign keys.
- Relationship diagram.
- Normalization decisions.
- Anomaly explanation.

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

A strong design uses tables because the data has distinct entities/relationships, not because normalization vocabulary demands arbitrary fragmentation.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Name used as unique key | Use stable key. |
| Many-to-many stored as comma-separated IDs | Use junction table. |
| Foreign key relationship only implied in notes | Represent it. |
| Everything split into one-column tables | Normalize pragmatically. |
| Repeated facts left without reason | Explain redundancy. |

## 12. Accessibility and low-resource alternatives

Use text-based schema notation when visual diagrams are difficult. Provide relationship descriptions alongside diagrams.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Entities | 5 |
| Keys | 5 |
| Relationships | 5 |
| Normalization | 5 |
| Anomalies | 5 |
| Independent schema | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner cannot identify unique rows/relationships or stores many-to-many values as an unstructured comma-separated field without justification.

## 14. Quick review
1. What is an entity?
2. What is a primary key?
3. What is a foreign key?
4. What is a junction table?
5. What is an update anomaly?
6. Why normalize?

## 15. Next step

**Previous / related:** [DAN05: SQL Basics and Relational Data](DAN05.md)  
**Next:** [DBE02: SQL CRUD and Joins on Practice Data](DBE02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
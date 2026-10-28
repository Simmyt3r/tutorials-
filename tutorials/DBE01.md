# DBE01: Entities, Tables, Primary Keys, Relationships and Normalization

**Module ID:** DBE01  
**Field / stage:** DBE · Database Administration and Data Engineering  
**Prerequisites:** [DAN05](DAN05.md) and [SDE03](SDE03.md) or equivalent database foundations  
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
flowchart TD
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

### Complete fourteen-column flat input

All labels/contacts below are synthetic. Empty second-product fields mean no second line item; they are not an unknown quantity for an existing line.

~~~csv
order_id,order_date,customer_id,customer_name,contact,ship_to,p1_id,p1_title,p1_qty,p1_price,p2_id,p2_title,p2_qty,p2_price
O01,2026-12-01,C01,Learner A,CONTACT-A,PLACE-A,P01,Notebook,2,100,P02,Pen,3,50
O02,2026-12-02,C01,Learner A,CONTACT-OLD,PLACE-A,P01,Notebook,1,120,P03,Folder,1,80
O03,2026-12-02,C02,Learner B,CONTACT-B,PLACE-B,P02,Pen,4,50,,,,
~~~

**Supplied registry note:** contact is defined as the customer's current contact label, and C01's approved label is CONTACT-A. Preserve the raw O02 value in a cleaning note before applying that correction. Do not infer a correction merely because another row differs.

### Worked relational design

~~~sql
PRAGMA foreign_keys = ON;
CREATE TABLE customers (
  customer_id TEXT PRIMARY KEY NOT NULL,
  display_name TEXT NOT NULL,
  current_contact TEXT NOT NULL
);
CREATE TABLE products (
  product_id TEXT PRIMARY KEY NOT NULL,
  title TEXT NOT NULL
);
CREATE TABLE orders (
  order_id TEXT PRIMARY KEY NOT NULL,
  order_date TEXT NOT NULL,
  customer_id TEXT NOT NULL REFERENCES customers(customer_id),
  ship_to_snapshot TEXT NOT NULL
);
CREATE TABLE order_items (
  order_id TEXT NOT NULL REFERENCES orders(order_id),
  line_no INTEGER NOT NULL CHECK(line_no > 0),
  product_id TEXT NOT NULL REFERENCES products(product_id),
  qty INTEGER NOT NULL CHECK(typeof(qty) = 'integer' AND qty > 0),
  unit_price INTEGER NOT NULL CHECK(typeof(unit_price) = 'integer' AND unit_price >= 0),
  PRIMARY KEY(order_id, line_no)
);
~~~

This is a **SQLite** schema; check syntax and constraints separately for other engines. PRAGMA foreign_keys must be enabled on each SQLite connection before transaction work, then tested.

**Expected mapping:** 2 customers, 3 products, 3 orders and 5 order_items. Order totals: O01 **350**, O02 **200**, O03 **200**, grand total **750**. Order-item prices are historical sale snapshots: Notebook at 100 and later 120 is not automatically an error. Shipping snapshots can also deliberately differ from a customer's current address.

**Relationships:** Customer→Orders and Order→Items are one-to-many; Products→Items is one-to-many; Order↔Product is many-to-many through Items. The composite key prevents duplicate line numbers within an order. Do not overwrite transaction history with a later catalogue price.

**Independent variation:** Model Learners, Courses and Enrolments. A learner may join several courses, and each course has several learners; Enrolments stores the pair of keys plus enrollment status. Explain why a comma-separated course list would make referential checks harder.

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

### Review answers

1. A distinct thing/concept whose facts are stored.
2. The declared value(s) uniquely identifying one row.
3. A declared reference to a parent key, enforced when the engine/connection supports it.
4. A table resolving a many-to-many relationship.
5. One repeated fact changes in one place but remains inconsistent elsewhere.
6. To represent dependencies/relationships clearly and reduce unintended redundancy—not to split every column.

### Targeted verification — 28 October 2026

SQLite schema and supplied normalization mapping were executed under Python 3.12.14 / SQLite 3.53.1: 2 customers, 3 products, 3 orders, 5 line items and totals 350/200/200 were checked. This is not independent learner validation.

## 15. Next step

**Previous / related:** [DAN05: SQL Basics and Relational Data](DAN05.md)  
**Next:** [DBE02: SQL CRUD and Joins on Practice Data](DBE02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
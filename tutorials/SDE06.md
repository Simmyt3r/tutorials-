# SDE06: Requirements, Architecture, Maintainability and Technical Decisions

**Module ID:** SDE06  
**Track / level:** Software Engineering · Level 4  
**Prerequisites:** [SDE05](SDE05.md), [SDE01](SDE01.md)  
**Practical outcome:** Document a small maintainable application with boundaries, decisions, dependencies and change tests.  
**Estimated time:** 5–7 hours  
**Primary tool:** Markdown, pencil and optional diagrams.net  
**Cost / account / platform:** Free offline design task  
**Content status:** Authored manuscript with scoped local checks described below; independent learner validation pending.  
**Verification scope:** See the targeted verification record; record learner/device execution separately.  

## 1. Start with a familiar problem

The simplest system that correctly solves the user's actual problem is often better than a collection of fashionable libraries. Good structure makes failures easy to identify.

**See the end product first:** Document a small maintainable application with boundaries, decisions, dependencies and change tests. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to:

1. Define component interfaces with inputs, outputs and failure contracts.
2. Write an architecture decision with alternatives and trade-offs.
3. Map a rule change to affected code, tests and documentation.
4. Design an independent queue with safe cancellation semantics.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE05](SDE05.md), [SDE01](SDE01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart TD
  A["Clarify user goal"]
  B["Write acceptance criteria"]
  C["Separate responsibilities"]
  D["Map data and failure paths"]
  E["Record decision and trade-offs"]
  F["Plan tests and maintenance"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Clarify user goal; 2. Write acceptance criteria; 3. Separate responsibilities; 4. Map data and failure paths; 5. Record decision and trade-offs; 6. Plan tests and maintenance. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Component | Part with one responsibility | Validation module |
| Interface | Contract between parts | create_order(input) |
| Coupling | How much parts depend on each other | DB code inside UI |
| ADR | Architecture decision record | Why SQLite |
| Acceptance criterion | Observable success requirement | Reject negative copies |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Markdown, pencil and optional diagrams.net. Free offline design task. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Document a small maintainable application with boundaries, decisions, dependencies and change tests.

1. Choose imaginary community print-counter app. Users need a quote, order capture and a daily summary; payment processing is explicitly out of scope.

2. List five functional requirements (quote, validate, save, list, summarize) and nonfunctional requirements (readability, backup, privacy, accessibility).

3. Draw three components: user interface -> service/validation -> storage. Add separate reports component reading validated data; annotate ownership of errors.

4. Define each interface with sample input/output, validation assumptions and failure behaviour. Example quote(3,True)=420; database failure produces an explicit pending/failed result.

5. Write text DFD: customer -> quote input -> validation -> orders store -> daily report; prevent raw secrets flowing into logs.

6. Record ADR-001: use Python standard library and local SQLite for first learning version. Reasons: free, offline and reproducible. Constraints: not a scalable or multi-user production system by itself.

7. Create a dependency map linking quote validation to API, DB, and tests; identify change impact if paper price rises from ₦40 to ₦50.

8. Design tests for amount calculation, invalid quantity, storage failure, duplicate order and denied access. Assign each a responsible module.

9. Define release checklist: accessible help text, docs, backups/restoration rehearsal, error states, log privacy and review; mark anything not executed as pending.

10. Write a one-page maintenance guide: setup, recovery, file locations, known limits, what not to do in production and how to request changes.



## 7. Worked result and checks

At ₦40 per page, 3 copies and ₦300 binding costs ₦420. With rate changed to ₦50, expected becomes ₦450. A configurable rate and tests reduce scattered changes.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Architect a fictional appointment queue with arrival, token number, wait status and cancellation. Supply interfaces, ADR, DFD, acceptance tests and two failure modes.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

### Complete appointment-queue design case

**Fictional scope:** Local queue tokens for a classroom desk. No real patient/client identities or payment. Roles are receptionist (create/cancel under the practice policy) and viewer (read the permitted status view only).

| Interface | Input | Result | Failure contract |
| --- | --- | --- | --- |
| create_token | request_id, fictional reference | New token/status after save | Duplicate request returns existing result or explicit conflict, never two tokens |
| queue_status | token_id | Waiting/cancelled/completed | Unknown token is not invented |
| cancel_token | token_id, trusted caller context | Cancel only that waiting token | Viewer denied; unknown token rejected; no unrelated mutation |
| next_waiting | Authorized service action | Next waiting token by stated order | Empty queue returns none, not a fake token |

**ADR-001 example:** Use one local SQLite database for the learning version. Alternative: CSV is easy to inspect but harder to update consistently across related records. Consequences: offline reproducibility and simple setup; concurrent multi-user operation, authentication and deployment need separate design/testing. Revisit if those requirements change.

**Acceptance trace:** Q01 and Q02 are waiting. Cancelling Q01 leaves Q02 waiting. Cancelling Q01 again follows the documented idempotent/conflict policy; it does not cancel Q02. A failed database write must not show a completed cancellation.

**Change-impact example:** Changing print cost 40→50 affects the quote rule, parameter/default configuration, expected totals (3 bound: 420→450), displayed price documentation and regression tests. It should not require changing unrelated token-cancellation logic. Label diagrams as design rather than evidence that these components were implemented.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: One monolithic file handles every responsibility; no error contracts; architecture diagrams without inputs; undocumented tool choice; assumed 'secure' by design.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **What belongs in an interface contract?** Inputs, output, validation, owner and failure behavior.
2. **What should an ADR compare?** The chosen approach, alternatives, reasons, constraints and consequences.
3. **Why test Q01 cancellation against Q02?** To detect accidental mutation of an unrelated token.
4. **What changes when the print rate rises?** The configurable rule, expected totals, displayed documentation and relevant tests.
5. **Does a design diagram prove implementation or security?** No; those claims need actual implementation and verification.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** Architecture exercise is not a production security sign-off; never describe simulations as operational outcomes.

### Targeted verification — 28 October 2026

The supplied pricing-change arithmetic and interface examples were reviewed as design artifacts. No queue service, multi-user architecture or production-security assessment was executed.

## 14. References and next step

- **Next learning step:** [SDE-C](SDE-C.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://arc42.org/

**Publication note:** Verification covers only the recorded examples and environment. It does not establish independent novice success, deployed-service behavior or a real-world security review.

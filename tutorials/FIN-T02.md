# FIN-T02: SQLite: Create a Balanced, Idempotent Practice Ledger

**Module ID:** FIN-T02  
**Track / level:** FIN · Financial technology tools · L4 laboratory  
**Prerequisites:** [FIN01](FIN01.md), [FIN03](FIN03.md)  
**Target skill:** Complete a safe, auditable exercise with Python 3 with built-in sqlite3, no package installation or internet required after Python is available.  
**Estimated time:** 3–4 hours  
**Status:** Authored lab instructions; independent learner/environment-specific validation is pending.  
**Safety:** Only fake identities, harmless fixtures, test mode, and authorized accounts. Never use live funds, genuine card details or credentials in tutorial repositories.

## 1. Tool and finished result

The only data is **invented**. A tutorial ledger is not certified accounting software: no durable production controls, RBAC, concurrency benchmark, recovery system or audited financial statements are claimed.

**Goal:** Execute a tiny local Python program that posts ₦2500 funding, ₦800 sale and ₦700 settled merchant payout; then deliberately replay the same funding event without adding extra value.

**Result to produce:** working simulation or actual authorized local/sandbox exercise, traceable checklist, corrected answer and truthful status labels.

## 2. Flow diagram

~~~mermaid
flowchart TD
 A[Receive verified synthetic event] --> B[Check debit equals credit]
 B --> C[BEGIN IMMEDIATE]
 C --> D{Event already posted}
 D -->|Yes| E[ROLLBACK and return false]
 D -->|No| F[Insert all journal lines]
 F --> G[COMMIT]
 G --> H[Check totals and unique event IDs]
~~~

**Text equivalent:** The learner creates or imports fake transaction data, checks evidence against expected money/state values, handles rejected or duplicated outcomes, then reports discrepancies without fabricating execution.

## 3. Useful words

| Term | Meaning | Example |
| --- | --- | --- |
| SQLite | Small embedded database | Local practice journal |
| Transaction | All-or-nothing database change | BEGIN to COMMIT |
| Constraint | Rule database enforces | Unique event and line |
| Journal line | One debit or credit posting | Settlement cash +250000 |
| Idempotency | One effect despite retries | Duplicate FUND-1 ignored |

## 4. Guided software practical

1. Open a local code editor and create the file **fin_ledger_lab.py**. Check Python is available with **python --version** (on some Windows setups use **py --version**). Use a non-production practice folder.
2. Paste the full code below. The script uses an in-memory SQLite database, so it **does not save customer balances** beyond one run.

~~~python
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("""
CREATE TABLE entry (
    event_id TEXT NOT NULL,
    line_no INTEGER NOT NULL,
    account TEXT NOT NULL,
    debit INTEGER NOT NULL DEFAULT 0 CHECK(debit >= 0),
    credit INTEGER NOT NULL DEFAULT 0 CHECK(credit >= 0),
    PRIMARY KEY(event_id, line_no),
    CHECK ((debit > 0 AND credit = 0)
        OR (credit > 0 AND debit = 0))
)
""")

def post(event_id, lines):
    if not lines or sum(d - c for _, d, c in lines) != 0:
        raise ValueError("Unbalanced or empty journal")
    try:
        db.execute("BEGIN IMMEDIATE")
        already = db.execute(
            "SELECT 1 FROM entry WHERE event_id = ? LIMIT 1",
            (event_id,)
        ).fetchone()
        if already:
            db.execute("ROLLBACK")
            return False
        for n, (account, debit, credit) in enumerate(lines, 1):
            db.execute(
                "INSERT INTO entry VALUES (?, ?, ?, ?, ?)",
                (event_id, n, account, debit, credit)
            )
        db.execute("COMMIT")
        return True
    except Exception:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise

funding = [
    ("settlement_cash", 250000, 0),
    ("wallet_liability", 0, 250000),
]
sale = [
    ("wallet_liability", 80000, 0),
    ("merchant_payable", 0, 70000),
    ("fee_revenue", 0, 10000),
]
payout = [
    ("merchant_payable", 70000, 0),
    ("settlement_cash", 0, 70000),
]

print("funded:", post("FUND-1", funding))
print("duplicate funded:", post("FUND-1", funding))
print("sale:", post("SALE-1", sale))
print("payout settled:", post("PAYOUT-1", payout))

print("NET DEBITS (kobo), negative = net credit:")
for account, net in db.execute("""
    SELECT account, SUM(debit-credit) AS net
    FROM entry GROUP BY account ORDER BY account
"""):
    print(account, net)

grand_total = db.execute(
    "SELECT SUM(debit-credit) FROM entry"
).fetchone()[0]
print("net journal difference:", grand_total)
assert grand_total == 0
assert db.execute(
    "SELECT COUNT(*) FROM entry WHERE event_id='FUND-1'"
).fetchone()[0] == 2
db.close()
~~~

3. Run **python fin_ledger_lab.py** or **py fin_ledger_lab.py**. Expected first four Boolean results: **True**, **False**, **True**, **True**.
4. Interpret net debits in kobo: **settlement_cash = +180000**, **wallet_liability = −170000**, **merchant_payable = 0**, **fee_revenue = −10000**. Sum = 0. A negative liability/revenue entry is a credit position, not a negative customer wallet.
5. Change the second funding event ID to **FUND-2** only if you intentionally want a **new** payment. Note why a new identifier for a repeated callback would bypass simple event-level deduplication. Payment posting also needs provider/reference uniqueness and order association.
6. Intentionally change a sale amount to 81000 without changing its credits. The program must raise **ValueError: Unbalanced or empty journal**, rather than posting a broken transaction.
7. This program demonstrates local atomicity and balance checks, but not multiple database writers, correct concurrent webhook processing, accounts reconciliation or provider settlement. Document those remaining requirements explicitly.

## 5. Repeat the work together

Using new invented amounts, fund 100000 kobo, sell 30000, merchant share 27000 and fee 3000. Compute the four final account net debit/credit positions and rerun with changed event IDs.

## 6. Independent task with different numbers

Extend the script with an **approved, confirmed refund** for an unspent ₦800 sale before any merchant payout: debit merchant_payable 70000, debit fee_revenue 10000 and credit wallet_liability 80000. Explain why that specific reversal **must occur before payout** in this simple exercise, and design a separate process for refunding a sale whose merchant was already paid.

**Deliverable:** The actual local source/workbook or redacted sandbox documentation if executed, plus test output and limitations. A paper-only route is valid for concepts but not certified software use.

## 7. Check your answer

Before the refund, sale gave payable ₦700, fee ₦100 and wallet decreased ₦800. The modeled reversal restores wallet liability by ₦800 and cancels the unpaid merchant payable and fee. After merchant payout there is no payable left to debit; the system must establish a new recovery/refund claim and obtain authorization rather than blindly using the same journal.

## 8. Troubleshooting table

| Symptom | Recovery |
| --- | --- |
| python not found | Try the local Python launcher or permitted installation; use paper ledger meantime |
| SyntaxError after copy | Ensure indentation and triple-quoted SQL were copied intact |
| Journal imbalance | Check debits equal credits in exact minor units |
| Duplicate event posted | Keep event IDs stable and uniqueness scoped to provider/payment reference |
| In-memory data disappears | This is intentional; persistent approved DB and backups are separate topics |

## 9. Knowledge check and answers

1. Which table key prevents duplicate line IDs? **PRIMARY KEY(event_id,line_no).** 2. What does BEGIN IMMEDIATE do? **Starts write transaction with a write reservation in SQLite.** 3. Why do post() checks precede commit? **Prevent unbalanced partial financial effects.** 4. Wallet after ₦800 sale? **₦1700.** 5. Is this production ready? **No.**

## 10. Marking rubric

| Criterion | Points |
| --- | ---: |
| Correct purpose and concepts | 5 |
| Guided lab done or labelled simulation | 5 |
| Independent changed-data exercise | 5 |
| Verified expected outcomes | 5 |
| Safe recovery from common faults | 5 |
| Responsible data and accessibility handling | 5 |
| **Total** | **30** |

**Suggested threshold:** 24/30, and mandatory success for data confidentiality, no false success assertions, exact minor-unit accounting and once-only behavior where the skill calls for it.

## 11. Offline and inclusive option

Copy the synthetic inputs to paper, mark every request, event and decision clearly, calculate outputs with a basic calculator and provide a text description of each arrow in the diagram. Readable screenshots, high-contrast worksheets and keyboard alternatives should be offered where practical. **Never certify a paper exercise as execution of the named program.**

## 12. Links and author-verification record

**Prerequisites:** [FIN01](FIN01.md), [FIN03](FIN03.md)  
**Next:** [FIN-T03](FIN-T03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official references:** [Python sqlite3](https://docs.python.org/3/library/sqlite3.html), [SQLite transactions](https://www.sqlite.org/lang_transaction.html), [SQLite constraints](https://www.sqlite.org/lang_createtable.html)

**Author verification:** Financial math and step descriptions were reviewed while writing; third-party sandbox credentials, desktop installs, learner assistive technology and independent end-to-end exercises have **not been executed or certified** by this authoring step.

# BLC-C: Blockchain and Distributed Systems Capstone — Local/Testnet Demonstration with No Real Funds

**Module ID:** BLC-C  
**Field:** BLC · Blockchain and Distributed Systems  
**Prerequisites:** BLC01–BLC05, SDE05 and NET01  
**Assessment type:** Local/test-network prototype plus threat/trade-off documentation  
**Estimated time:** 4–8 hours after prerequisites  
**Outcome:** Build a small learning demonstration on a local chain or test network, document trust assumptions, transaction lifecycle, security risks and why an ordinary database may be preferable  
**Tools:** Local simulator/dev chain or public testnet using valueless test assets only  
**Safety:** Never use real funds, mainnet credentials, production wallets or valuable private keys. Do not solicit investments or represent the prototype as audited production code.  
**Status:** Complete written capstone specification; BLC01–BLC05 remain required prerequisites before attempting it  
**Reviewed:** 19 October 2026

> The capstone includes a mandatory question most blockchain tutorials mysteriously misplace: why not use a normal database?

## 1. Choose a narrow demonstration

Examples:

- append-only classroom certificate record;
- local escrow-state simulation with test assets;
- simple vote/tally demonstration with clearly documented limitations;
- shared asset registry;
- transaction lifecycle visualizer.

Do not use real money, speculative tokens or production custody.

## 2. Trust and architecture statement

Before implementation, document:

- participants/nodes;
- who can write/read;
- trust assumptions;
- what consensus/replication provides;
- what it does not provide;
- where off-chain data lives;
- what happens when keys are lost;
- ordinary-database alternative.

## 3. Demonstration flow

~~~mermaid
flowchart LR
    Client[Local/test client] --> Sign[Sign test transaction]
    Sign --> Network[Local/test network]
    Network --> Validate[Validate/execute]
    Validate --> Ledger[Replicated ledger state]
    Ledger --> Verify[Inspect receipt/state]
~~~

**Text alternative:** A local or test client creates and signs a valueless test transaction, the local/test network validates and executes it, ledger state changes, and the learner verifies the receipt and resulting state.

## 4. Security and failure cases

Test/document at least:

- invalid input;
- rejected transaction;
- duplicate/replayed user action where relevant;
- insufficient test balance or gas-equivalent;
- contract/application failure;
- lost-test-key recovery limitations;
- incorrect network selection;
- state verification after failure.

## 5. Database comparison

~~~mermaid
flowchart TD
    Need[Need shared state] --> Parties{Multiple writers with limited mutual trust?}
    Parties -->|No| DB[Prefer ordinary database unless another requirement exists]
    Parties -->|Yes| Audit{Need replicated tamper-evident consensus properties?}
    Audit -->|No| DB
    Audit -->|Yes| Chain[Consider blockchain/distributed ledger trade-offs]
    Chain --> Cost[Document cost complexity privacy and governance]
~~~

**Text alternative:** If there is not a genuine multi-party trust/replication requirement, prefer an ordinary database. If there is, consider whether consensus/tamper-evident replication is actually needed, then document the added cost, complexity, privacy and governance trade-offs.

## 6. Required deliverables

- Architecture/trust diagram
- Local/testnet setup note
- No-real-funds statement
- Small working demonstration
- Transaction lifecycle evidence
- Failure-case log
- Key-custody learning note
- Security limitations
- Blockchain-versus-database decision memo
- README with teardown/reset steps

## 7. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Trust/architecture reasoning | 15 |
| Local/testnet implementation | 15 |
| Transaction lifecycle | 15 |
| Failure/security testing | 20 |
| Key/custody understanding | 10 |
| Database comparison | 15 |
| Documentation/reproducibility | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with all critical conditions passed.

## 8. Critical conditions

Do not pass if the learner:

- uses real funds or production keys;
- tells another person to send money to the demonstration;
- claims the learning contract is production-audited;
- cannot explain key-loss consequences;
- ignores a simpler database alternative;
- hides failed/reverted transactions;
- copies deployed contract code without understanding its core state changes.

## 9. Completion

**Previous required modules:** [BLC01](BLC01.md) → [BLC02](BLC02.md) → [BLC03](BLC03.md) → [BLC04](BLC04.md) → [BLC05](BLC05.md)  
**Next:** Related distributed-systems, security or fintech practice  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written blockchain capstone specification using only local/test-network resources, with explicit no-real-funds rules, security/failure evidence and a mandatory ordinary-database comparison. Live learner/security validation remains pending.

## 10. Worked answer: fictional certificate-status ledger and database alternative

**Simulation only; no real wallet, contract, transaction, testnet action, or security audit is claimed.** Use two authorized issuer roles and a demo certificate token ID CERT-0001 with no person-linked data. A proposal says an issuer may mark it VALID or REVOKED, and a reader can inspect the current state.

**Model test matrix:**

| Case | Expected state/evidence | Real observation |
| --- | --- | --- |
| Authorized issue CERT-0001 | State VALID with inspectable test receipt | NOT RUN |
| Unapproved issuer attempts state change | Rejected; current state unchanged | NOT RUN |
| Authorized revoke | State REVOKED with new history entry | NOT RUN |
| Repeated revoke | Defined idempotent rejection or no-op | NOT RUN |
| Wrong network/wallet | Stop; no operation on real funds | NOT RUN |

**Architecture explanation:** Roles need an explicit authorization source. Hashes or signatures do not prove that the original certificate data was truthful. Do not store real student identities on an immutable public ledger. A lost private test key may prevent further action; do not portray it as recoverable merely because the token history persists.

**Required database comparison:** If only one institution issues and manages certificates, a normal SQL database with permissions, backups and audit logs is probably simpler, cheaper, easier to correct and easier to respect privacy rights. A ledger would need a justified multi-party trust requirement, not marketing language.

**Independent variation:** A certificate is entered with the wrong fictional title. Propose a correction or revocation record that preserves a test history without declaring immutable incorrect data automatically fixable. No live blockchain activity is part of the written answer.

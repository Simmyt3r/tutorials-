# BLC04: Gas, Transaction Lifecycle, Failure Cases and Security

**Module ID:** BLC04  
**Field / stage:** BLC · Blockchain and Distributed Systems  
**Prerequisites:** [BLC03](BLC03.md)  
**Outcome:** Trace a test transaction from signing to inclusion/finality, explain gas/resource cost and analyze common smart-contract failure/security cases without exploiting real systems.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Local/testnet transaction explorer or supplied transaction traces.  
**Safety/ethics:** Only local/test networks and authorized code. No exploit attempts against public contracts or theft scenarios.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A failed blockchain transaction can both fail to do what you wanted and still consume resources. Distributed computing remains committed to character building.

## 1. Why this matters

Blockchain applications fail across signing, nonce/state, fees, contract logic and network inclusion. Security review needs more than checking whether a transaction eventually shows Success.

## 2. Learning objectives

1. Trace transaction lifecycle.
2. Explain gas/resource metering conceptually.
3. Recognize revert and out-of-gas/resource failures.
4. Identify replay/double-action/idempotency concerns at application level.
5. Recognize authorization/reentrancy/input-order risks conceptually.
6. Write a safe failure test plan.

## 3. Core model

~~~mermaid
flowchart LR
    Need[Need or question] --> Assumptions[Trust and constraints]
    Assumptions --> Design[Choose design]
    Design --> Test[Test safely]
    Test --> Compare[Compare outcome and alternatives]
    Compare --> Decide[Record decision and limits]
~~~

**Text alternative:** Start with the real need, state trust assumptions and constraints, choose a design, test it safely, compare the result with alternatives, then record the decision and limitations.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Gas | Resource-metering unit used by EVM execution. |
| Fee | Network cost paid according to protocol rules. |
| Nonce | Per-account transaction sequence value in Ethereum-style systems. |
| Pending | Submitted but not yet included/finalized. |
| Revert | Execution failure rejecting state changes. |
| Reentrancy | External call pattern that can unexpectedly re-enter contract logic before state is safely updated. |

## 5. Core ideas

### 1. Lifecycle

Create/sign → broadcast → pending pool → block inclusion → increasing confidence/finality.

### 2. Gas/resource limits

Execution consumes metered resources; inefficient or failing calls may still incur cost on real networks.

### 3. Failure categories

Invalid signature/nonce, insufficient balance, fee issues, revert, network delay and application-state conflict differ.

### 4. Authorization

Contract functions should enforce who can do what rather than trusting the UI.

### 5. Reentrancy and external calls

State/update ordering and guard patterns matter when contracts call untrusted external code.

### 6. Security evidence

Use tests/static review/sandbox traces; never learn by probing unauthorised value-bearing contracts.

## 6. Guided activity: trace five test transactions

1. Inspect a successful test transfer/contract call.
2. Record sender, nonce, gas/resource fields, pending/included/finalized status.
3. Inspect one intentional revert.
4. Inspect one authorization failure.
5. Inspect one repeated-action case.
6. Explain which failures changed state and which did not.
7. Create a test case for external-call/reentrancy reasoning using pseudocode, not a real exploit.
8. Write user-facing error handling for each category.

### Expected evidence

The learner distinguishes transaction/network failure from contract-level rejection and describes state effects correctly.

## 7. Repeat with a different scenario

Compare two transactions with different resource usage and explain why price/cost is not the same as business value.

## 8. Independent task: transaction failure matrix

Create a 10-case local/testnet transaction test matrix covering lifecycle, resource, permission and application-state failures.

### Deliverables
- Lifecycle diagram.
- 10-case matrix.
- State-change expectations.
- Security notes.
- User-facing recovery messages.
- No-real-funds declaration.

## 9. Failure and recovery flow

~~~mermaid
flowchart TD
    Start[Run or inspect] --> Valid{Expected and authorized?}
    Valid -->|Yes| Evidence[Record evidence]
    Valid -->|No| Stop[Stop and diagnose]
    Stop --> Cause[Find logic key network or state cause]
    Cause --> Fix[Apply one safe fix in sandbox/testnet]
    Fix --> Retry[Retry]
    Retry --> Valid
~~~

**Text alternative:** Run or inspect the system. If behavior is unexpected or unauthorized, stop, identify whether the cause is logic, keys, network or state, make one safe sandbox/testnet correction and retry.

## 10. Model answer / checking guidance

A strong matrix includes failure cases before release and does not rely on the frontend to enforce permissions.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| UI restriction considered security | Enforce on contract/backend. |
| Revert assumed free | Real networks may still charge execution/resources. |
| Pending = final | Distinguish inclusion/finality. |
| Security tested on public victim contract | Use owned sandbox. |
| All failures called network error | Classify them. |

## 12. Accessibility and low-resource alternatives

Use supplied traces/tables if network explorers are visually inaccessible. No live funds or high-powered environment is needed.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Lifecycle | 5 |
| Gas/resource concept | 5 |
| Failure classification | 5 |
| Authorization/security | 5 |
| Recovery UX | 5 |
| Independent matrix | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner attempts unauthorized exploitation, uses real funds for failure experiments or relies solely on UI controls for contract authorization.

## 14. Quick review
1. What is gas?
2. What is pending?
3. What is a nonce?
4. What is revert?
5. Why enforce authorization in the contract/system?
6. Why avoid public exploit testing?

## 15. Current official references
- Ethereum transactions: https://ethereum.org/developers/docs/transactions
- Ethereum development documentation: https://ethereum.org/developers/docs/
- OWASP Smart Contract Security Verification Standard: https://owasp.org/projects/smart-contract-security-verification-standard

## 16. Next step

**Previous / related:** [BLC03: Smart Contract Logic and Sandbox/Test-Network Execution](BLC03.md)  
**Next:** [BLC05: Blockchain Versus an Ordinary Database](BLC05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided/independent practice, safe test-network framing, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
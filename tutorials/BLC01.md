# BLC01: Ledgers, Replication, Consensus and Trust Assumptions

**Module ID:** BLC01  
**Field / stage:** BLC · Blockchain and Distributed Systems  
**Prerequisites:** SDE05 + NET01 or equivalent software/network foundations  
**Outcome:** Explain why a distributed ledger exists, what replication and consensus do, and when the trust assumptions are materially different from an ordinary database.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper ledger simulation or local software only; no wallet or funds required.  
**Safety/ethics:** No real funds, tokens or financial promises. This lesson is conceptual and comparative.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A blockchain is not a database that attended a cryptocurrency conference. Its point is the trust model.

## 1. Why this matters

Distributed ledgers make sense only when multiple parties need shared state under trust/coordination constraints that justify the additional complexity.

## 2. Learning objectives

1. Explain ledger and replicated state.
2. Explain consensus conceptually.
3. Identify participants and trust assumptions.
4. Recognize forks/finality conceptually.
5. Compare permissioned and permissionless settings.
6. State when a normal database may be simpler.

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
| Ledger | Ordered record of transactions/state changes. |
| Replication | Maintaining copies of state across multiple nodes. |
| Consensus | Process/rules allowing nodes to agree on accepted state. |
| Validator/node | Participant checking or maintaining network state. |
| Finality | Confidence/guarantee that accepted history will not be reversed under the protocol assumptions. |
| Trust assumption | What parties or conditions the system relies on. |

## 5. Core ideas

### 1. Shared state

A ledger records accepted state transitions so participants can reconstruct current state.

### 2. Replication

Copies improve resilience but create the problem of agreeing when messages/order differ.

### 3. Consensus

Consensus is the protocol/incentive stack for agreeing on state, not merely a synonym for proof-of-work or proof-of-stake.

### 4. Finality and forks

Distributed systems can temporarily disagree; protocols define how canonical history becomes accepted.

### 5. Trust models

Permissioned systems rely on known members/governance; permissionless systems use open participation with protocol/economic assumptions.

### 6. Database comparison

If one trusted operator can own writes and ordinary audit logs suffice, a conventional database can be cheaper, faster and easier.

## 6. Guided activity: simulate a replicated class ledger

1. Create three paper/node ledgers.
2. Submit five numbered transactions.
3. Deliver transaction 4 late to one node.
4. Compare temporary disagreement.
5. Choose a simple class consensus rule for ordering.
6. Reconcile all ledgers.
7. List what the rule trusts.
8. Compare the same task with one central database owner.
9. Write one reason the blockchain-style approach is and is not justified.

### Expected evidence

The learner can explain why replication creates coordination needs and names explicit trust assumptions.

## 7. Repeat with a different scenario

Use a fictional supply-chain handoff with three organizations instead of one class.

## 8. Independent task: trust-model comparison

Compare a centralized database and a distributed ledger for a fictional multi-organization certificate registry.

### Deliverables
- Actors.
- Shared-state need.
- Trust assumptions.
- Consensus/replication explanation.
- Central-database alternative.
- Recommendation.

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

A strong answer may reject blockchain if one trusted issuer already controls authoritative writes and audit requirements are modest.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Consensus = everyone agrees instantly | Explain protocol/finality. |
| Replication assumed sufficient | Agreement rules still matter. |
| Blockchain automatically removes trust | Trust moves into protocol, software, governance and keys. |
| Database alternative ignored | Compare it. |
| Throughput/cost omitted | Include trade-offs. |

## 12. Accessibility and low-resource alternatives

Use cards, tactile sequences or text tables. No live network is needed to demonstrate the concept.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Ledger/state | 5 |
| Replication | 5 |
| Consensus/finality | 5 |
| Trust assumptions | 5 |
| Database comparison | 5 |
| Independent recommendation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner claims blockchain eliminates trust entirely or cannot explain why a normal database may be preferable.

## 14. Quick review
1. What is a ledger?
2. What is replication?
3. What is consensus?
4. What is finality?
5. What is a trust assumption?
6. When might a normal database be better?

## 15. Current official references
- Ethereum consensus mechanisms: https://ethereum.org/developers/docs/consensus-mechanisms
- Ethereum blocks: https://ethereum.org/developers/docs/blocks/

## 16. Next step

**Previous / related:** BLC specialization entry point after SDE05 + NET01  
**Next:** [BLC02: Hashing, Signatures, Wallets and Key Custody](BLC02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided/independent practice, safe test-network framing, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
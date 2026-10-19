# BLC05: Blockchain Versus an Ordinary Database — Document When Not to Use It

**Module ID:** BLC05  
**Field / stage:** BLC · Blockchain and Distributed Systems  
**Prerequisites:** [BLC01](BLC01.md) through [BLC04](BLC04.md)  
**Outcome:** Compare blockchain and conventional database architectures against one problem and produce an explicit use/do-not-use recommendation.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Architecture comparison worksheet, paper diagrams or document editor.  
**Safety/ethics:** No financial solicitation or token design. The task is architectural decision-making.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> Sometimes the most advanced blockchain decision is 'PostgreSQL.'

## 1. Why this matters

A specialization is incomplete if it teaches only how to use the technology. Mature engineering includes rejecting it when trust, performance, privacy, cost or governance make another architecture better.

## 2. Learning objectives

1. Define system actors/writers/readers.
2. Compare trust/governance needs.
3. Compare performance/cost/latency.
4. Compare privacy/deletion requirements.
5. Compare audit/tamper-evidence needs.
6. Issue a justified architecture decision.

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
| Centralized database | Database controlled by one organization/authority. |
| Distributed ledger | Shared replicated ledger under a consensus/governance model. |
| Immutability | Difficulty of altering accepted historical records; practical meaning depends on system/governance. |
| Throughput | Amount of work/transactions handled per time. |
| Governance | Rules/processes for changes, membership and disputes. |
| Data minimization | Reducing stored data, especially permanent/public data. |

## 5. Core ideas

### 1. Writers and trust

If one trusted owner legitimately controls writes, consensus may add little.

### 2. Auditability

Append-only logs and signed records can provide audit evidence without public blockchain.

### 3. Privacy and deletion

Permanent replicated data can conflict with privacy/deletion needs; avoid putting sensitive data directly on-chain.

### 4. Performance/cost

Consensus and replication add overhead.

### 5. Governance

A blockchain still needs software upgrades, key recovery policies, validator/member rules and dispute processes.

### 6. Decision quality

Choose blockchain only if its trust/coordination benefits outweigh complexity compared with a conventional architecture.

## 6. Guided activity: choose architecture for certificate verification

1. Define issuer, learner, verifier and administrator.
2. Ask who is allowed to issue/update/revoke.
3. Define trust disputes.
4. Compare a signed centralized registry versus a shared ledger.
5. Compare privacy/deletion.
6. Compare operating cost and recovery.
7. Decide whether public, permissioned or no blockchain is justified.
8. Write the strongest argument against your own recommendation.

### Expected evidence

The learner can defend a no-blockchain decision where appropriate and identifies governance/key risks in blockchain options.

## 7. Repeat with a different scenario

Compare architectures for a small shop inventory system, where a conventional database should usually dominate.

## 8. Independent task: architecture decision record

Evaluate blockchain versus an ordinary database for one fictional multi-party workflow and write a concise architecture decision record.

### Deliverables
- Actors/trust model.
- Requirements.
- Database option.
- Blockchain option.
- Trade-off table.
- Recommendation.
- Counterargument.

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

A strong answer does not start from 'we want blockchain'; it starts from requirements and may conclude the technology is unjustified.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Immutability means impossible to change anything | Clarify protocol/governance realities. |
| Sensitive data placed on public chain | Keep private data off-chain/minimized. |
| No governance plan | Specify it. |
| Token added without need | Avoid speculative extras. |
| Database not seriously compared | Make comparison mandatory. |

## 12. Accessibility and low-resource alternatives

The entire exercise can be completed with diagrams and tables offline.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Requirements | 5 |
| Trust/governance | 5 |
| Database option | 5 |
| Blockchain option | 5 |
| Trade-offs | 5 |
| Decision/counterargument | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner assumes blockchain is automatically more secure, private, decentralized or appropriate without evidence.

## 14. Quick review
1. When may a database be enough?
2. What is governance?
3. Why avoid sensitive on-chain data?
4. What is throughput?
5. Does blockchain remove administrators/governance?
6. What makes an architecture decision defensible?

## 15. Current official references
- Ethereum consensus mechanisms: https://ethereum.org/developers/docs/consensus-mechanisms
- OWASP Smart Contract Security Verification Standard: https://owasp.org/projects/smart-contract-security-verification-standard

## 16. Next step

**Previous / related:** [BLC04: Gas, Transaction Lifecycle, Failure Cases and Security](BLC04.md)  
**Next:** [BLC-C: Blockchain Local/Testnet Capstone](BLC-C.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided/independent practice, safe test-network framing, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
# BLC03: Smart Contract Logic and Sandbox/Test-Network Execution

**Module ID:** BLC03  
**Field / stage:** BLC · Blockchain and Distributed Systems  
**Prerequisites:** [BLC02](BLC02.md) plus basic programming logic  
**Outcome:** Read and test a tiny state-changing contract in a local sandbox or test network using only valueless test resources.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Local EVM sandbox, browser IDE/test environment or pseudocode simulation; no mainnet deployment.  
**Safety/ethics:** No real funds and no production contract. Use throwaway test accounts only. Never paste valuable private keys into browser tools.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> Smart contracts are programs with unusually expensive and public ways to discover bugs.

## 1. Why this matters

Smart contracts encode state transitions that may be difficult to reverse after deployment. Beginners should learn deterministic state logic, permissions and tests in a sandbox before touching public networks.

## 2. Learning objectives

1. Explain contract state/function concept.
2. Distinguish read-only and state-changing operations.
3. Write simple preconditions.
4. Test authorized/unauthorized paths.
5. Use local/test-network deployment safely.
6. Explain immutability/upgrade caveats conceptually.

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
| Smart contract | Program deployed to a blockchain address/state environment. |
| State | Persistent contract data. |
| Function | Callable contract behavior. |
| Transaction | Signed request that may change network state. |
| View/read call | Operation that reads state without changing it under normal execution semantics. |
| Revert | Transaction execution failure that rejects state changes while still potentially consuming resources. |

## 5. Core ideas

### 1. Deterministic rules

Contract behavior should be explicit for the same state/input.

### 2. State changes

Writes require transactions and network execution; reads may be local/RPC calls.

### 3. Preconditions

Check caller authorization, valid ranges and state before changes.

### 4. Events/logs

Contracts can emit structured logs for applications and audit workflows.

### 5. Testing first

Normal, boundary, unauthorized and repeated-call cases matter before deployment.

### 6. Deployment risk

Public deployment and upgrade patterns vary; irreversible mistakes are why this curriculum stays local/testnet.

## 6. Guided activity: test a tiny approval registry

1. Define state: owner and approved[address] boolean.
2. Define read function isApproved.
3. Define owner-only setApproved.
4. Write tests for owner success, non-owner rejection, repeated update and unknown address.
5. Deploy or simulate locally/testnet.
6. Execute tests using valueless accounts.
7. Record transaction/state before and after.
8. Explain what would be risky about deploying unreviewed code publicly.

### Expected evidence

Unauthorized state changes fail and the learner can explain the difference between a read and a state-changing transaction.

## 7. Repeat with a different scenario

Create a simple counter with max boundary and owner reset.

## 8. Independent task: sandbox smart-contract exercise

Implement or fully specify a tiny local/testnet contract with one stored value, one permission rule and at least six tests.

### Deliverables
- Contract/pseudocode.
- State/function table.
- Permission rule.
- Six tests.
- Test evidence.
- Risk/limitations note.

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

A strong contract is intentionally small and the test set includes attempts that should fail.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Mainnet used for learning | Stay local/testnet. |
| Only success tests | Test rejection paths. |
| Authorization omitted | Define caller permissions. |
| Read/write distinction ignored | Explain state transition. |
| Contract assumed easy to patch | Document deployment/upgrade risk. |

## 12. Accessibility and low-resource alternatives

Use pseudocode or a local simulator when browser IDE/tooling is inaccessible or hardware/network is limited.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| State/functions | 5 |
| Read/write distinction | 5 |
| Permissions | 5 |
| Tests | 5 |
| Sandbox execution | 5 |
| Risk explanation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if real funds are used or an unreviewed learner contract is deployed to a production/value-bearing network.

## 14. Quick review
1. What is contract state?
2. What changes state?
3. What is a precondition?
4. Why test unauthorized calls?
5. What is revert?
6. Why use sandbox/testnet?

## 15. Current official references
- Ethereum smart contracts: https://ethereum.org/developers/docs/smart-contracts/
- Deploying smart contracts: https://ethereum.org/developers/docs/smart-contracts/deploying/

## 16. Next step

**Previous / related:** [BLC02: Hashing, Signatures, Wallets and Key Custody](BLC02.md)  
**Next:** [BLC04: Gas, Transaction Lifecycle, Failure Cases and Security](BLC04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided/independent practice, safe test-network framing, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
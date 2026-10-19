# BLC02: Hashing, Signatures, Wallets and Key Custody Concepts

**Module ID:** BLC02  
**Field / stage:** BLC · Blockchain and Distributed Systems  
**Prerequisites:** [BLC01](BLC01.md)  
**Outcome:** Explain hashes, digital signatures, addresses and wallet/key custody without exposing or generating valuable real-world credentials.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper examples or local/test-only cryptographic demo; throwaway test keys only if needed.  
**Safety/ethics:** Never paste, share or request real private keys/seed phrases. Do not move real cryptocurrency.  
**Status:** Complete written tutorial; live learner/system validation remains pending  
**Reviewed:** 19 October 2026

> A private key is not a password with a helpful Forgot key? button waiting nearby.

## 1. Why this matters

Blockchain security depends heavily on cryptographic keys. Understanding what hashes and signatures prove, and what they do not, prevents dangerous key-handling myths.

## 2. Learning objectives

1. Explain hash properties conceptually.
2. Explain public/private key roles.
3. Explain digital signatures.
4. Distinguish address, wallet software and key material.
5. Describe custody risks.
6. Design a safe test-key handling checklist.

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
| Hash | Fixed-size digest derived from input; small input changes produce different outputs. |
| Private key | Secret value used to authorize/sign. |
| Public key | Value derived from a private key used in verification schemes. |
| Digital signature | Cryptographic proof that the holder of a private key authorized specific data under the scheme. |
| Wallet | Software/hardware managing keys and constructing/signing transactions. |
| Seed/recovery phrase | Human-readable backup material used by some wallet schemes to derive keys. |

## 5. Core ideas

### 1. Hashes

Hashes support integrity checks and identifiers but do not encrypt data.

### 2. Signatures

Signatures prove authorization by a key under cryptographic assumptions; they do not prove the human owner's identity unless identity binding exists elsewhere.

### 3. Addresses

Addresses are identifiers derived/used by a network; they are not secrets.

### 4. Wallets versus keys

Wallet software is an interface/tool; the private key/seed is the critical secret.

### 5. Custody

Self-custody shifts recovery/security responsibility to the holder. Loss or exposure can be irreversible.

### 6. Test keys

Use disposable local/test-network keys for learning; never reuse them for value.

## 6. Guided activity: paper-signature and custody model

1. Hash two similar fictional messages using supplied example digests or a local hash tool.
2. Observe that the digests differ.
3. Draw private key → signature → public verification conceptually.
4. Classify address, public key, private key and seed phrase as public/private.
5. Create a threat table for screenshot, cloud note, shared chat and lost device.
6. Write a safe test-key rule.
7. Explain why a signature does not prove real-world identity by itself.

### Expected evidence

The learner correctly treats private key/seed material as secret and distinguishes hashing from encryption.

## 7. Repeat with a different scenario

Use a test wallet scenario with device loss and recovery planning, still with zero value.

## 8. Independent task: key-custody safety brief

Write a one-page conceptual security plan for a test-only blockchain classroom lab.

### Deliverables
- Hash explanation.
- Signature flow.
- Wallet/key distinction.
- Secret classification.
- Custody threat table.
- Test-only handling rules.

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

A strong plan prohibits real seed phrases in screenshots, chats, repositories and exercises and clearly states recovery limitations.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Hash = encryption | Different concepts. |
| Address treated as secret | Usually public identifier. |
| Wallet equals coins | Wallet manages authorization/keys; network state records assets. |
| Seed phrase stored in chat | Never for real credentials. |
| Signature = verified legal identity | Identity binding is separate. |

## 12. Accessibility and low-resource alternatives

Concepts can be taught entirely with paper diagrams and supplied test values. No learner needs to create a real wallet.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Hash concept | 5 |
| Signature concept | 5 |
| Key roles | 5 |
| Wallet/address distinction | 5 |
| Custody risks | 5 |
| Safety brief | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if real keys/seed phrases are requested, shared, stored in the repo or used with real funds.

## 14. Quick review
1. What is a hash?
2. Is hashing encryption?
3. What does a signature show?
4. What is a private key?
5. What is a wallet?
6. Why use disposable test keys?

## 15. Current official references
- Ethereum accounts: https://ethereum.org/developers/docs/accounts/
- Ethereum transactions: https://ethereum.org/developers/docs/transactions/

## 16. Next step

**Previous / related:** [BLC01: Ledgers, Replication, Consensus and Trust Assumptions](BLC01.md)  
**Next:** [BLC03: Smart Contract Logic and Sandbox/Test-Network Execution](BLC03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided/independent practice, safe test-network framing, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/system validation remains pending.
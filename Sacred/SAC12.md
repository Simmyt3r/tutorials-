# SAC12: How Cloud Backups, Recovery and Restore Verification Work

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** managed backup platforms, object stores and recovery services  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

Backups are about recovering **usable** data, not merely copying bytes. Providers need snapshots, transaction logs, encryption, key lifecycle, retention, immutability, access controls, independent regions and restore testing. RPO is maximum tolerated loss window; RTO is time target to restore operations. This miniature makes separate dummy copies and verifies SHA256 equality.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[Original data]-->B[Versioned backup]
 B-->C[Protected separate storage]
 C-->D[Restore drill]
 D-->E[Compare checksums]
 E-->F[Recovery report]
~~~

**Text equivalent:** A Original data  → B Versioned backup ; B → C Protected separate storage ; C → D Restore drill ; D → E Compare checksums ; E → F Recovery report . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC12` then `python Sacred/lab.py check SAC12`. Examine `restore.json` for three matching digests.
~~~

**Inspect:** `Sacred/_work/SAC12/` → source.txt, backup.txt, restored.txt, restore.json. All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

All three SHA256 hashes match for the synthetic file, proving exact byte equality in that test, not recovery of a running production application.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Inspect three files in the SAC12 work directory. They must have identical content immediately after the demo, with hashes recorded in `restore.json`.
2. Explain the source→backup→restore path and why a checksum match is stronger than merely seeing a filename exist.
3. Edit the **restored** practice copy to simulate corruption. `check SAC12` must fail due to its manifest mismatch; compare original and restored content before resetting.
4. Make separate-location scenario: laptop disk and removable encrypted backup; note copying files within the same failed disk isn't a resilient backup.
5. Create fictional RPO 24 hours and RTO four hours. These are service targets, **not verified recovery performance** in the classroom.
6. Design a seven-point restore checklist: authority, version selection, isolated destination, integrity, application schema compatibility, access permission and sign-off.
7. Compare database backup (logical/physical), file backup, incremental and point-in-time recovery. A file copy during active database writes may be inconsistent without a supported backup protocol.
8. In a real system, test key management, restoration into a fresh instance and different failure types. Protect backups from ransomware with immutable/offline copies when appropriate.

## 6. Troubleshooting and recovery

If hashes differ, preserve evidence, find corrupted copy and restore from known-good source rather than editing the declared digest to hide corruption.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC12` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No encryption, incremental snapshots, point-in-time replay, separate availability zones, legal retention policy, immutable storage or disaster exercises.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Prepare backup/restore plan for a fictional three-page student handbook site with RPO/RTO, two storage locations, access controls and one true restore evidence table.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** Why is a backup job reporting Success insufficient to prove your users' data is recoverable?

**Expected reasoning:** Describe which state is durable, who authorizes operations, what a replay/failure looks like and what the miniature leaves unimplemented. Using a correctly verified test value does not justify generalizing to customer-scale services.

## 10. Assessment (30 points)

| Category | Points |
| --- | ---: |
| Define provider responsibilities | 5 |
| Diagram request/control flow accurately | 5 |
| Set up and verify the local mini | 5 |
| Complete independent changed-data task | 5 |
| Diagnose limits or a deliberate failure | 5 |
| Security, permissions and honest evidence | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30; claims of having executed software require real observed output, not copy-pasted example results.

## 11. Further reading

**Official documentation:** https://aiven.io/docs/products/postgresql/concepts/pg-backups  
**Next:** [SAC13](SAC13.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.

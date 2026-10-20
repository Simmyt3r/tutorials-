# SAC16: How Dataset Hubs Version and Govern Training Data

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Hugging Face Datasets and dataset registries  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

A dataset hub is not merely a file download. Useful dataset platforms support versioned assets, searchable metadata, licensing, provenance, processing scripts, splits, documentation and access controls. Public ML datasets require copyright/consent assessment and sensitive-data minimization. Our miniature registers a **three-row synthetic CSV** with revision and SHA256.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart TD
 A[Collect permitted sample]-->B[Validate schema and consent]
 B-->C[Write dataset and card]
 C-->D[Version and checksum]
 D-->E[Review provenance/license]
 E-->F[Consumer loads pinned version]
~~~

**Text equivalent:** A Collect permitted sample  → B Validate schema and consent ; B → C Write dataset and card ; C → D Version and checksum ; D → E Review provenance/license ; E → F Consumer loads pinned version . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC16` then `python Sacred/lab.py check SAC16`. Use text editor or CSV-capable spreadsheet; no cloud account.
~~~

**Inspect:** `Sacred/_work/SAC16/` → datasets/rev1/practice.csv and dataset_registry.json. All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

Registry matches CSV file digest and declares three rows. No real dataset upload, indexing or download service exists.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Open `datasets/rev1/practice.csv`: it has three fake topic records with IDs. No real student identifiers are present.
2. Inspect registry: revision `rev1`, SHA256 and row count 3. Explain provenance, version, checksum and distinction between a dataset revision and model revision.
3. Add one synthetic row to a **copy** of CSV. `check SAC16` should now detect a changed checksum; record the required new revision rather than silently modifying `rev1`.
4. Write a DATASET_CARD.md design with purpose, fields, collection process, legal basis/consent, licence, limitations, train/validation/test split policy and known bias.
5. Create safe data dictionary: id is a synthetic row ID, topic is one of `files/typing`. Avoid real names, identity numbers, phone contacts and unintended PII.
6. Explain why train/test leakage can arise when the same person or near-identical documents appear across splits; choose group-aware/temporal separation where appropriate.
7. Calculate example topic counts: files=2, typing=1. This describes the invented CSV only, not any actual learner population.
8. Design an update process: add rev2, recalculate hash, review licensing, ensure downstream code pins exact version and document breaking schema changes.

## 6. Troubleshooting and recovery

Wrong hash after editing rev1 → create a new version with documented change; never falsify manifest. If a dataset accidentally contains private data, stop sharing and handle incident.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC16` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No Git/Xet, Parquet streaming, search indexing, license moderation, restricted datasets, dataset viewer or distributed storage.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Design a five-row synthetic crop-name dataset with a card, revisions, checksum, consent/rights statement, clean splits and bias notes.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** Why is the presence of a downloadable CSV insufficient to prove the data may legally and ethically be used to train AI?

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

**Official documentation:** https://huggingface.co/docs/hub/en/datasets  
**Next:** [SAC17](SAC17.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.

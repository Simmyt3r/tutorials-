# SAC13: How the Hugging Face Model Hub Stores Models and Revisions

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Hugging Face Hub model repositories, Git/Xet asset storage  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

A model hub stores model weights, configs, tokenizer artifacts, metadata, licenses, revisions and access rules. Hugging Face's current Hub integrates Git-based collaboration with specialized efficient storage for large ML artifacts (Xet). Hosting the file is different from serving predictions or training the model. The mini stores a **tiny fake weights JSON**, a model card and a SHA256 manifest; it is not a Hub-compatible API.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[Model card and license]-->B[Versioned repository]
 B-->C[Artifact storage]
 C-->D[Revision identifier]
 D-->E[Download and verify hash]
 E-->F[Load for inference]
~~~

**Text equivalent:** A Model card and license  → B Versioned repository ; B → C Artifact storage ; C → D Revision identifier ; D → E Download and verify hash ; E → F Load for inference . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC13` and `python Sacred/lab.py check SAC13`. Inspect the stored SHA256 in `model_registry.json`.
~~~

**Inspect:** `Sacred/_work/SAC13/` → models/rev1/toy-model.json, MODEL_CARD.md and model_registry.json. All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

A file, a card and a digest form a tiny revisioned registry. No actual training, model download or Hugging Face authorization has occurred.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Open `models/rev1/toy-model.json`; inspect placeholder weights `[1,-1]`. This is not a useful trained language model and has no tokenizer.
2. Read `MODEL_CARD.md`: note its intentionally limited declaration. Draft fields a real model card needs: task, training data, license, intended use, limitations, evaluation, bias, security and author.
3. Compare a revision name (`rev1`) with an immutable artifact SHA256: a human-friendly label can move; a content hash identifies bytes.
4. Modify the fake weights on a disposable copy and run `check SAC13`, expecting a hash/integrity failure; the proper action is a new reviewed revision, not an unrecorded replacement.
5. Design download flow: client chooses repo+revision, checks permissions, retrieves files, verifies integrity, checks license and loads model with compatible runtime.
6. List real storage issues: large weights, resumable download, deduplication, binary formats, malicious pickle execution risks, gated/private models and storage quotas.
7. Explain the difference between model, dataset and Space repositories in the Hub. All are collaborative versioned assets, but their serving/runtime semantics differ.
8. If using a real Hugging Face account later, verify current policies and use fine-grained read/write tokens. Never commit a `hf_...` token or private weights to an open training repo.

## 6. Troubleshooting and recovery

Wrong checksum → treat it as changed artifact; record a new revision. Unsupported/untrusted model format → refuse unsafe deserialization.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC13` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No Hub-compatible API, Git/Xet backend, large file streaming, pull requests, repository ACLs, model loading, inference hardware or moderation.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Design a model registry for three pretend versioned image classifiers with license, data lineage, metrics, access policy and a safe download/verifier.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** Why does storing model weights and a README not automatically create a usable hosted inference API?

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

**Official documentation:** https://huggingface.co/docs/hub/en/repositories  
**Next:** [SAC14](SAC14.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.

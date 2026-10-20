# SAC17: How Docker Hub and OCI Container Registries Work

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** Docker Hub, GitHub Container Registry and OCI distribution  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

An OCI registry serves image manifests, configuration and content-addressed layers. A human-friendly tag (e.g., `v1`) can point to a different digest over time; an immutable digest is much more precise. Real registries need access controls, upload sessions, retention, antivirus/vulnerability reporting and storage garbage collection. The mini creates **one metadata record only**, not a runnable OCI image or Docker API.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[Source Dockerfile]-->B[Build image layers]
 B-->C[Tag reference]
 C-->D[Push manifest/layers]
 D-->E[Registry auth and storage]
 E-->F[Pull and verify digest]
~~~

**Text equivalent:** A Source Dockerfile  then B Build image layers  ; B then C Tag reference  ; C then D Push manifest/layers  ; D then E Registry auth and storage  ; E then F Pull and verify digest . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC17
python Sacred/lab.py check SAC17
~~~

**Result location:** `Sacred/_work/SAC17/`. Inspect `registry.json`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

Registry record contains repository tutorial/example, tag v1 and SHA256-form digest. No image can be pulled from this lab.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Open `registry.json`; inspect `repository`, `tag`, `digest` and the explicit manifest-metadata-only warning.
2. Explain image *layers* and manifest. The digest in the toy was calculated from fake bytes: it is a valid SHA256-shaped string, not a valid OCI image.
3. Draw developer → build → registry → runtime pull. Note the account/provisioning control plane and per-repository permissions.
4. Make an example policy: development can push to `test`, release automation alone can push to `stable`; users can only pull approved digests.
5. Explain how image signing/provenance, vulnerability scanning, pinned base images, build reproducibility and resource limits protect supply chains.
6. For an authorized Docker-capable machine, a closer **real OCI registry** can be started following official `registry:2` documentation. Bind port to `127.0.0.1` and use only synthetic local images; stop/remove when finished.
7. Distinguish Docker image registry from *hosting* a running container. Pulling an image does not run a website or route a domain.
8. Draft five test cases: manifest lookup, unknown tag, unauthorized push, immutable digest, and corrupted layer download. Mark security tests NOT IMPLEMENTED in the metadata-only toy.

## 6. Common problems and how to recover

If a student expects `docker pull` to work, explain missing OCI upload/download protocol and actual layer blobs. No demo port is a real registry endpoint.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC17` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No OCI API, real layers, uploads, garbage collection, signing, auth, TLS, scanning or content distribution.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Design a private registry for two fictional app images, with tags/digests, build provenance, scan gate, rollback and access policy.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why is pinning a deployment to a verified image digest generally more repeatable than using mutable tag latest?

**Model answer direction:** Identify the security, scale, persistence and operational boundaries. Distinguish storing bytes or displaying JSON from a production service with customers, promises and consequences.

## 10. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Explain real platform architecture | 5 |
| Follow correct mini implementation | 5 |
| Independently change/test synthetic example | 5 |
| Inspect and report actual verification evidence | 5 |
| Identify production gaps and failures | 5 |
| Privacy, ethics, operations and documentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. No production capability or hosted vendor equivalence is certified.

## 11. Official reference and continuation

**Documentation:** https://docs.docker.com/docker-hub/  
**Next:** [SAC18](SAC18.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.

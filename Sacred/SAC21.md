# SAC21: How GitHub Actions Automates Builds and Release Gates

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** GitHub Actions, CI/CD build runners and artifacts  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

CI watches source control events and runs repeatable checks in a controlled runner. CD then publishes only permitted artifacts, often after review. Workflow identity, access permissions, dependencies, secrets, artifact retention and branch/environment protection are crucial. SAC21 implements a **single local static-file check and copy**. The real repository also includes a GitHub Actions workflow for running `Sacred/lab.py check` on Sacred changes, but a workflow file isn't proof that it ran.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[Commit or PR]-->B[Workflow trigger]
 B-->C[Ephemeral runner]
 C-->D[Install and run checks]
 D-->E[Build artifact]
 E-->F[Approve or reject release]
~~~

**Text equivalent:** A Commit or PR  then B Workflow trigger  ; B then C Ephemeral runner  ; C then D Install and run checks  ; D then E Build artifact  ; E then F Approve or reject release . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC21
python Sacred/lab.py check SAC21
~~~

**Result location:** `Sacred/_work/SAC21/`. Inspect `src/index.html, dist/index.html, build.json`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

Source and distribution files match byte-for-byte. Local build worked, but not a real GitHub-hosted CI invocation.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Inspect `src/index.html`: it has `<h1>CI build input</h1>` and no private tokens.
2. Inspect copied `dist/index.html` and compare its SHA256 to the source. The checker validates identical content.
3. Open `build.json`: notice two toy gates `html_heading`, `artifact_exists` and an outcome field. Do not call this a deployed production release.
4. Inspect `.github/workflows/sacred-tests.yml`, which uses checkout, Python and the 25-lab isolated check. Read its triggers and least-privilege `contents: read` permission.
5. Describe GitHub-hosted runner: its environment is temporary; environment-specific versions, dependency integrity, test output and job permissions matter.
6. Prepare test for deliberately removing the `<h1>` on a **copy** of source, then rerunning the build policy. The toy `run` recreates source, so a real CI script would need to check the edited source without resetting it.
7. Sketch release gates: lint→unit tests→integration tests→artifact→manual approval→deploy preview→production. Mark steps not implemented.
8. Explain how untrusted PR code could exfiltrate credentials if run with write-permission secrets. Avoid combining untrusted contributions and unrestricted tokens.
9. Document how a failed workflow should block deployment instead of deleting tests for a green badge.
10. Optional advanced: on a disposable GitHub repo, create a test-only workflow and observe a real run's job logs/status. Never grant production tokens for a lab.

## 6. Common problems and how to recover

If GitHub workflow is not running, inspect repository Actions permissions, path filter, YAML syntax and trigger type. A locally passing `check` does not prove hosted workflow availability.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC21` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No actual runner in local lab, git event dispatch, artifact signing, PR gates, deployment environments, secret isolation or protected production release.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Design a CI pipeline for fictional static training portal with four checks, PR handling, least-privilege permissions, uploaded evidence and rollback decision.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why should CI tests triggered by untrusted contributions not receive unrestricted production secrets?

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

**Documentation:** https://docs.github.com/en/actions  
**Next:** [SAC22](SAC22.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.

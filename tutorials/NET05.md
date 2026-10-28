# NET05: Git, Automation and Safe DevOps for Beginners

**Module ID:** NET05  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET04](NET04.md), [DEV01](DEV01.md)  
**Outcome:** Commit the actual changed files, run a local release gate, capture deliberate failures and verify a reviewed recovery.  
**Time:** 3–6 hours  
**Status:** Written tutorial with scoped local checks; classroom, Windows, browser and real infrastructure validation pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart TD
 A[Small source change]-->B[Local Git commit]
 B-->C[Review diff and tests]
 C-->D[CI check]
 D-->E[Authorized release]
 E-->F[Log, monitor and revert]
~~~

**Text description:** Review a small source change, stage and commit its intended files, run the defined local/CI gate, then authorize a release with monitoring and a verified recovery path.

## 3. Beginner vocabulary

**Git** tracks source history; **commit** records snapshot; **branch** isolates work; **pull request** reviews changes; **CI** runs automatic checks; **CD** assists delivery; **secret** must not enter source history.

## 4. Guided practical from zero

1. In a disposable project with README and one sample index.html (or .md) write a minor safe change: update a practice page title. No real login credentials.
2. Inspect working folder and Git repository state. If authorized Git is installed, initialize project or use existing throwaway repo, and run:

~~~sh
git status
git add README.md
git diff --cached
git commit -m "docs: clarify beginner instructions"
git log -1 --oneline
~~~

3. Explain git add stages intended file changes; git diff --cached reviews exactly staged content; commit records them. If no changes or identity not set, the commit may fail and that must be logged.
4. Contrast tracked source with generated outputs. Add secrets and machine-specific config to ignore files before they are created, while knowing ignore rules do not erase secrets committed previously.
5. Define a simple CI check for Markdown presence/links or a tiny scripted unit test. Treat any workflow YAML as proposed until executed in an authorized repository.
6. Draw branch → review → tests → merge → deployment to staging → production approval. Never automatically deploy from unreviewed PRs or untrusted contributors using powerful credentials.
7. Plan release log with SHA, changed files, test result, operator, rollback target and linked issue. A green CI check cannot prove real user acceptance or data correctness by itself.
8. Demonstrate safe failure: automated build fails for broken link. The remedy is update file and rerun checks, not deleting the failing test.
9. Note that history rewriting to "hide" exposed credentials does not replace revocation/rotation. Secret exposure requires an incident response.
10. Compare manual release and controlled automated release, explaining trade-offs and ownership. Use least privilege and environment protections.

### Runnable local gate and corrected staging sequence

Use [NET-C's supplied starter](NET-C.md) in a new disposable project. Its generator writes `public/`, README and TESTS; save its checker as `check_site.py` at the project root. Add `.gitignore` containing `__pycache__/`, `.env`, `.env.*` and `!.env.example`. Use only dummy placeholders in `.env.example`. Local Git identity can be configured for this lab with `git config user.name "Lab Learner"` and `git config user.email "learner@example.invalid"` after initialization.

```bash
git init
git add README.md TESTS.md public check_site.py make_portal.py .gitignore
git diff --cached
git commit -m "feat: add synthetic local portal and checks"
python check_site.py public
git switch -c clarify-practice-title
```

Now change the heading in `public/index.html` from `Study Note Portal A` to `Study Note Portal B`; the checker verifies structural/content rules, while the HTTP smoke check must verify the chosen release marker independently. Run the checker, then stage the file you actually changed:

```bash
git add public/index.html
git diff --cached
git commit -m "docs: clarify practice portal heading"
git log -2 --oneline
git status --short
```

The original short sequence above stages README only: it is correct only when README was the intended changed file. Do not claim a page change was committed when only README was staged. Expected here: two commits, reviewed page diff, clean worktree. Save the known-good commit ID from the initial commit in the release record.

For the failure gate, change `lessons/network.html` in the homepage link to `lessons/missing.html` in this disposable branch. `python check_site.py public` must exit nonzero. Preserve the result, repair the link, and rerun successfully before committing/promoting. Changing the test to ignore the missing file bypasses the learning goal. Add a second failure: remove one synthetic data record and confirm rejection. The checker is limited to this starter's contract, not a universal web audit, credential scanner or browser test.

A local gate is a CI **simulation** until an approved hosted workflow actually executes it. A proposed hosted job can run `python check_site.py public` from the checkout with minimal read permissions and no deployment credentials. Record command, exit code, commit, checks, reviewer and promotion decision; do not invent a hosted run or production approval. For recovery use a reviewed `git revert` of the page-change commit on a clean lab tree and verify the marker again. A revert preserves history but does not revoke leaked secrets or restore unrelated runtime data.

## 5. Guided variation

Only the README was meant to be staged, but git status shows a private .env file untracked. Explain how to ensure it stays out of commit and why past exposure still requires rotation.

## 6. Independent challenge

Write a small Git workflow for a practice tutorial repository, including one commit, two code/document checks, review, staging, release evidence and rollback plan. Use simulated status where tools are unavailable.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

The staged diff must contain only intended public documents. CI is a gate for defined tests, not a blanket guarantee of security or operational readiness.

## 8. Faults and troubleshooting

Commit fails due identity → configure legitimate local author; secrets in history → revoke/rotate; CI success but broken UI → add manual smoke tests; branch conflict → review changes.

## 9. Five questions with answers

What is Git commit? Version snapshot. What is stage? Select intended changes. Does green CI imply production safe? No. Should .env with secrets be committed? No. What is rollback target? Known-good version.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Core principles and vocabulary | 5 |
| Guided task or labelled simulation | 5 |
| Independent changed-data task | 5 |
| Correct diagnostic/evidence | 5 |
| Safe recovery and rights | 5 |
| Plain language and accessible diagram | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Written design work must not be misreported as an operationally deployed, tested service.

## 11. Offline and low-resource route

Draw topology and labelled sample files without connecting to any network. Use printed command/output examples and include a text alternative for the diagram. Record NOT RUN for actual terminal/deployment tests.

## 12. Progression and sources

**Next:** [NET-C](NET-C.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.github.com/en/get-started/using-git/about-git

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.



**Scoped verification (28 October 2026):** Executed supplied subnet calculations, Bash file copy/rename/compare and named-file cleanup, JSON restore plus changed-backup failure, portal generation/overwrite refusal, link/data/public-inventory checks, local HTTP responses and broken-link 404, separate-tree byte comparison and post-restore HTTP checks, and Git stage/branch/commit/revert. Checked fictional cost arithmetic, Python syntax and Markdown fences. Windows/PowerShell, browser layout/keyboard/accessibility, real DNS/TLS/router/cloud behavior, independent backup storage and learner handoff remain unverified. Local HTTP/content recovery is not production deployment or full RPO/RTO evidence.

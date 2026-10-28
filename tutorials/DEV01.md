# DEV01: Environments, Git Releases and Secret Handling

**Module ID:** DEV01  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [E02](E02.md), [I04](I04.md), [F05](F05.md), [CSC07](CSC07.md)  
**Practical outcome:** Separate development, test and production concerns; trace a release from change to approval; keep credentials out of repositories.  
**Estimated time:** 2–3 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Written lesson with scoped local verification; container, platform and novice review pending  
**Last tested:** 28 October 2026, selected local Git/Python/HTTP/SQLite routes; see verification record. No independent learner or container execution claimed.

## 1. What you will learn

Separate development, test and production concerns; trace a release from change to approval; keep credentials out of repositories.

## 2. Map of the workflow

~~~mermaid
flowchart TD
  Work[Development: make a change] --> PR[Review and CI]
  PR --> Stage[Test environment: verify]
  Stage --> Decision{Release approved?}
  Decision -->|Yes| Prod[Production: controlled release]
  Decision -->|No| Work
~~~

**Text alternative:** Make a development change, review it and run checks, verify it in a separate test environment, then approve a controlled release or return the change for correction.

## 3. Key vocabulary

| Term | Meaning | Example |
| --- | --- | --- |
| Environment | Place and configuration where software runs | Laptop versus test server |
| Release | Reviewed version made available to users | v1.2.0 |
| Commit | Saved Git history snapshot | a documented change |
| Secret | Credential that must remain confidential | an API token |
| Configuration | Settings that differ by environment | database host |

## 4. Why this matters

A student web app may work perfectly on a laptop yet fail on a shared server. Separating **development**, **testing/staging**, and **production** reduces the chance of experimenting with people's real data. Git records **what** changed; a release record also documents **why, who approved it, and how to recover**.

## 5. Guided lab: a traceable release (offline-friendly)

Use a new **disposable** folder, never an existing application with live credentials.

1. Create a folder named `hello-release` and a text file `index.html` containing `<h1>Version 1</h1>`.
2. Open a terminal in that folder. With Git installed, run:

~~~bash
git init
git add index.html
git commit -m "feat: create demo homepage"
git log --oneline -1
~~~

If Git asks for identity, configure a name/email for this local learning repository; do not share personal details in public screenshots. Git may initialize the branch under a locally configured name. Record the commit identifier, not a guessed branch name.

3. Edit the heading to `Version 2`; inspect `git diff`; commit the reviewed change.
4. Create a **paper or Markdown release record**:

~~~text
Release: v0.2.0
Environment: local testing only
Change: demo heading v1 to v2
Evidence: file reopened; title reads Version 2
Commit: <paste the actual git commit ID>
Approval: learner/self-review, not production approval
Recovery: use a known-good copy or git revert after review
~~~

5. Create `.gitignore` with the following lines and commit it:

~~~gitignore
.env
.env.*
!.env.example
__pycache__/
.venv/
~~~

6. Create `.env.example` containing `DEMO_API_TOKEN=replace-me`. **Do not create, print, or commit a real key**. Run `git add .gitignore .env.example`, check `git status --short` to ensure only intended files are staged, then run `git commit -m "docs: document safe local configuration"`.

**Checkpoint:** The commit history records both demo versions; the release record identifies the actual commit; configuration is represented only by placeholders.

### Concrete release and recovery checks

Run these commands only in the disposable `hello-release` repository after committing Version 2. If Git requires identity, use `git config user.name "Lab Learner"` and `git config user.email "learner@example.invalid"` locally in this repository. Do not change global identity for the exercise.

```bash
git status --short
git rev-parse HEAD
git tag -a lab-v2 -m "Local practice release, not production approval"
git show lab-v2:index.html
git log --oneline -- index.html
```

Expected: a clean status before tagging, an actual full commit ID, Version 2 content and two content commits. A tag labels a commit; it does not prove review or prevent later tag movement. Record the resolved ID in the release note. Create `.env` containing only `DEMO_API_TOKEN=not-a-real-secret`, then run `git check-ignore .env` (prints `.env`) and `git ls-files .env` (prints nothing). `.env.example` must remain tracked. Ignore rules do not untrack files already committed and do not scan history for leaked credentials.

For a code-recovery rehearsal, first ensure the working tree is clean. Find the **Version 2 heading-change commit** using `git log --oneline -- index.html`, then run `git revert <actual-heading-change-commit-id>` (replace the angle-bracket placeholder; do not type it literally). Save the editor message. Reopen `index.html` and confirm Version 1, then inspect `git log -3 --oneline`. This creates a new reversal commit and preserves the original change. If a conflict appears, stop and inspect; in this disposable exercise `git revert --abort` returns to the pre-revert state. Do not use hard reset as a substitute for this shared-history recovery exercise.

| Environment | Endpoint | Owner | Data/access |
| --- | --- | --- | --- |
| Development | local file | learner | synthetic, local user |
| Staging | 127.0.0.1:8080 in later lab | lab reviewer | synthetic, local machine |
| Production design only | no endpoint created | fictional service owner | authorization and real release controls required |

Record actual tool versions, commit IDs and outputs. A locally self-reviewed tag and revert demonstrate version tracking, not production deployment, credential rotation or an independent approval.

## 6. Guided decision exercise

A developer wants to reuse a production database for testing because it has "better examples." Explain why that creates availability, permission and privacy risks. Propose synthetic data and an isolated test database instead. Record which changes require manual approval.

## 7. Independent task

Plan the release of a **fictional campus library site**. Provide a three-environment matrix (URL/owner/data/access), a five-step release checklist, a rollback decision, and three examples of data that must never be committed. Use no real credentials or users.

## 8. Worked answer / expected results

| Environment | Data | Access | Release check |
| --- | --- | --- | --- |
| Local development | Invented books | One developer | File opens |
| Staging | Synthetic borrow requests | Review team | Smoke tests pass |
| Production | Real authorized records | Restricted operators | Approved change and monitoring |

A good checklist: change reviewed → tests green → secrets verified outside Git → staging checked → approved promotion and monitoring. Examples of forbidden commits: password, private key, and personal data export.

## 9. Troubleshooting

| Symptom | Safe response |
| --- | --- |
| `git commit` reports identity unknown | Set Git identity locally, retry |
| A secret was accidentally committed | Stop sharing, revoke/rotate the secret; removing a file alone does **not** erase Git history |
| Test environment has production data | Stop, isolate and follow responsible incident escalation |
| Cannot install Git | Make a paper commit/release log with two versions and marked changes |

## 10. Mini-project

Write a release procedure for a fictional appointment-booking application. Show separate configuration, authorization to release, verification and a rollback trigger. Never test against a real service.

## 11. Knowledge check with answers

1. **Why staging?** To validate changes without affecting live users.
2. **Does Git protect API keys automatically?** No; prevention, external secret storage and rotation are needed.
3. **What does a release identifier link to?** The exact reviewed code/artifact and change record.
4. **Why synthetic data?** It avoids privacy and operational risk during practice.
5. **Does deleting a leaked key from the latest commit fix exposure?** No; revoke/rotate and follow incident procedure.

## 12. Paper/offline route

Draw the release flow and compare two hand-written HTML versions. Record an invented commit ID clearly labelled **simulation**, not proof that Git ran.

## 13. Assessment rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains the concept and boundary | 5 |
| Follows the guided task or accurate simulation | 5 |
| Repeats independently with changed data | 5 |
| Records valid observable evidence | 5 |
| Diagnoses mistakes and outlines recovery | 5 |
| Handles safety, privacy and communication | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; **critical condition:** never mark mastery if it relies on fabricated execution/restore evidence or unsafe access. Accessible paper reasoning may demonstrate concepts but cannot prove successful live deployment or restoration.

## 14. Recap and onward path

**Previously:** [E02](E02.md), [I04](I04.md), [F05](F05.md), [CSC07](CSC07.md)  
**Next:** [DEV02](DEV02.md)  
**Capstone:** [DEV-C](DEV-C.md) (requires all DEV01–DEV05)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Further reading:**
- [GitHub Actions and workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Docker official documentation](https://docs.docker.com/)
- [Python standard library](https://docs.python.org/3/library/)

**Author verification:** See the scoped verification record below. Independent novice/platform validation remains pending.



**Verification record (28 October 2026):** Executed local Git tagging, placeholder ignore checks and heading-change revert; five strict calculator tests plus a deliberately failing assertion; ZIP rebuild equality, unpacked tests and dirty-source build refusal; loopback HTTP A/B markers, wrong-marker and stopped-server failures; and the isolated SQLite integrity/row/compatibility restore drill. Checked supplied metric arithmetic, Python syntax and Markdown fences. Docker is unavailable in the verification environment: image build/run, container networking, hosted Actions execution, independent novice use and cross-platform behavior remain unverified. The local HTTP route is not container evidence.

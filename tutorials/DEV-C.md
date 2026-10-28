# DEV-C: DevOps and Reliability Capstone — Deploy, Observe, Break Safely and Recover a Small Service

**Module ID:** DEV-C  
**Field:** DEV · DevOps, DevSecOps and Service Reliability  
**Prerequisites:** DEV01–DEV05. Those lessons remain required before this capstone can be taken.  
**Assessment type:** Isolated lab deployment + controlled failure/recovery drill  
**Estimated time:** 6–12 hours  
**Outcome:** Deploy a small non-production service through a repeatable release path, observe it, introduce controlled lab failures, recover via rollback/restore and document the incident  
**Tools:** Local containers or isolated test deployment, version control, CI simulation, logs/monitoring and backup artifacts  
**Safety:** Lab/test environment only. No deliberate outage, destructive drill or credential testing on production/shared services. Use synthetic data and test secrets.  
**Status:** Complete written capstone specification; Written DEV01–DEV05 lessons are available; independent live capstone validation remains pending  
**Reviewed:** 28 October 2026

> Reliability training should break things. The important phrase, naturally ignored by civilization whenever possible, is **things you are authorized to break**.

## 1. Capstone scenario

Use a tiny service such as:

- static frontend + small API;
- CRUD demo with synthetic database;
- health-check endpoint;
- local containerized web service.

## 2. Release pipeline

~~~mermaid
flowchart TD
    Commit[Reviewed commit] --> Check[CI checks]
    Check --> Artifact[Versioned artifact]
    Artifact --> Deploy[Test deployment]
    Deploy --> Verify[Health and smoke checks]
    Verify --> Observe[Logs metrics and backup state]
~~~

**Text alternative:** Begin from a reviewed commit, run CI checks, create a versioned artifact, deploy it to a test environment, run health/smoke verification, then observe logs, metrics and backup state.

## 3. Mandatory controls

Before any failure drill:

- environment clearly marked non-production;
- secrets not committed to source;
- known-good version identified;
- backup/restore path verified where state exists;
- health/smoke checks defined;
- rollback method documented;
- blast radius limited.

## 4. Controlled failure drills

Perform or simulate at least three:

1. application configuration error;
2. dependency/service unavailable;
3. bad release requiring rollback;
4. state restore from backup (when database state exists);
5. resource/health threshold breach.

Never use a destructive experiment against public/shared systems without explicit authorization.

## 5. Incident and recovery flow

~~~mermaid
flowchart TD
    Alert[Alert or failed smoke check] --> Triage[Confirm impact and scope]
    Triage --> Stop[Stop further rollout/change]
    Stop --> Choose{Rollback or fix forward?}
    Choose -->|Rollback| Known[Restore known-good version/state]
    Choose -->|Fix forward| Patch[Apply reviewed minimal fix]
    Known --> Verify[Health and data checks]
    Patch --> Verify
    Verify --> Review[Incident timeline lessons and follow-up actions]
~~~

**Text alternative:** When an alert or failed smoke check appears, confirm impact, stop further rollout, choose rollback or a minimal reviewed fix, verify service/data health, then document the incident and follow-up actions.

## 6. Evidence required

- environment/release diagram;
- versioned release identifier;
- CI/smoke-check evidence;
- secret-handling note;
- monitoring/log examples;
- backup/restore evidence when stateful;
- three controlled failure drills;
- rollback or fix-forward evidence;
- incident timeline;
- post-incident improvements.

## 7. Assessment rubric (100 points)

| Area | Points |
| --- | ---: |
| Environment/release discipline | 15 |
| CI/artifact verification | 10 |
| Deployment and smoke tests | 15 |
| Logs/monitoring | 10 |
| Secret/dependency safety | 10 |
| Backup/restore | 10 |
| Failure drills and rollback/recovery | 20 |
| Incident review/change control | 10 |
| **Total** | **100** |

**Suggested mastery:** 75/100 with all critical conditions passed.

## 8. Critical conditions

Do not pass if:

- failure drills are performed against unauthorized production/shared systems;
- secrets are committed to source/history;
- rollback is claimed without evidence;
- stateful recovery is claimed without tested restore evidence;
- failed checks are bypassed merely to complete deployment;
- incident evidence is fabricated.

## 9. Completion

**Previous required modules:** DEV01–DEV05  
**Next:** Production-oriented reliability practice only after appropriate authorization, supervision and organization-specific procedures  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written DEV capstone specification for isolated deployment, monitoring, controlled failure, rollback/restore and incident review with a 100-point rubric. Written DEV01–DEV05 lessons are available; independent live capstone validation remains pending.

## 10. Worked answer: isolated release-failure and rollback scenario

**Paper scenario only:** A fictional local service has an endpoint /health. The known-good artifact version v1 is expected to return HTTP 200 with response status ok and a source/version label. Candidate v2 contains a deliberately incorrect health response in a non-production lab. No production deployment, outage, secret use or genuine rollback is asserted here.

**Expected acceptance table:**

| Stage | Expected result | Observed |
| --- | --- | --- |
| v1 known-good smoke check | /health 200, correct version | NOT RUN |
| Candidate v2 pre-release check | Detect the incorrect response and stop promotion | NOT RUN |
| Controlled isolated v2 drill | Health check identifies failure without affecting others | NOT RUN |
| Restore v1 | Same known-good response and version | NOT RUN |
| Post-incident evidence | Timeline, owner, root-cause hypothesis and preventive action | NOT RUN |

**Model incident note:** Trigger: v2 fails its pre-defined smoke check. Immediate response: stop further promotion and protect stateful data. If the environment is fully isolated and approved, the team may restore the versioned v1 artifact and test both application health and stored-data integrity. If the rollback itself is untested, report RECOVERY UNVERIFIED rather than declaring success. Time to recovery can only be calculated from genuine timestamps, not invented numbers.

**Independent variation:** A configuration change causes a failing dependency only on v2. The expected response is to verify scope, compare known-good configuration safely, avoid exposing environment secrets, and choose the smallest reviewed rollback or correction. Never introduce faults against real shared production resources for a classroom exercise.



## 11. Concrete offline/local starting pack

Use DEV01's disposable release repository, DEV02's tested calculator artifact, DEV03's static HTML and smoke script, DEV04's supplied alert windows and DEV05's separate SQLite restore drill. These demonstrate distinct components; do not claim the static web server uses the bookings database or calculator unless you implement and test that integration. A Python-only local HTTP route is available when Docker cannot run; record container work as NOT RUN.

| Drill | Controlled change | Expected failure | Recovery proof |
| --- | --- | --- | --- |
| Wrong release | Serve Release X while the smoke check expects B | Nonzero smoke exit despite reachable HTTP | Serve known-good A; A smoke check passes |
| Wrong configuration | Point smoke check at a different unused loopback port | Connection failure; verify port is unused first | Restore the documented endpoint; smoke passes |
| Dependency unavailable | Stop only the disposable local HTTP server | Connection failure | Restart known-good server; smoke passes |
| State recovery | Run DEV05's synthetic SQLite drill | Restored snapshot excludes post-backup B03 | Two expected rows, integrity/column checks and source unchanged |

The wrong-port drill is a client configuration failure; the stopped server is a dependency from the smoke client's perspective. They do not demonstrate a multi-service application dependency outage. Record real commands, exit codes, versions, timestamps and outputs. For a paper route label every outcome simulated; an unexecuted simulation cannot prove live deployment or restoration.

Define a separate change record for each drill: expected signal, owner, allowed scope, known-good commit/artifact, stop condition, action, verification and remaining uncertainty. Run a successful baseline first. A deliberately bad version belongs only to an explicitly approved isolated fault drill; a failed candidate must not be promoted as a successful release. Capture a failed test, corrected pass, artifact hash and unpacked-artifact test from DEV02. A source hash alone does not prove the running service has that source: compare the served marker and deployment identity too.

For the 10 backup/restore rubric points, this starting route requires the standalone state exercise and its clearly scoped evidence even though the web page is stateless. A stateless-only alternative must agree an equivalent asset/configuration reconstruction assessment with the assessor in advance; never award database recovery points for restarting a container. Finish with three evidence-backed findings and two follow-up improvements. Copying the reference drill without independent changed-input reasoning and a reproducible handoff is insufficient for mastery.


**Verification record (28 October 2026):** Executed local Git tagging, placeholder ignore checks and heading-change revert; five strict calculator tests plus a deliberately failing assertion; ZIP rebuild equality, unpacked tests and dirty-source build refusal; loopback HTTP A/B markers, wrong-marker and stopped-server failures; and the isolated SQLite integrity/row/compatibility restore drill. Checked supplied metric arithmetic, Python syntax and Markdown fences. Docker is unavailable in the verification environment: image build/run, container networking, hosted Actions execution, independent novice use and cross-platform behavior remain unverified. The local HTTP route is not container evidence.

# DEV-C: DevOps and Reliability Capstone — Deploy, Observe, Break Safely and Recover a Small Service

**Module ID:** DEV-C  
**Field:** DEV · DevOps, DevSecOps and Service Reliability  
**Prerequisites:** DEV01–DEV05. Those lessons remain required before this capstone can be taken.  
**Assessment type:** Isolated lab deployment + controlled failure/recovery drill  
**Estimated time:** 6–12 hours  
**Outcome:** Deploy a small non-production service through a repeatable release path, observe it, introduce controlled lab failures, recover via rollback/restore and document the incident  
**Tools:** Local containers or isolated test deployment, version control, CI simulation, logs/monitoring and backup artifacts  
**Safety:** Lab/test environment only. No deliberate outage, destructive drill or credential testing on production/shared services. Use synthetic data and test secrets.  
**Status:** Complete written capstone specification; DEV01–DEV05 and live lab validation remain pending prerequisites  
**Reviewed:** 19 October 2026

> Reliability training should break things. The important phrase, naturally ignored by civilization whenever possible, is **things you are authorized to break**.

## 1. Capstone scenario

Use a tiny service such as:

- static frontend + small API;
- CRUD demo with synthetic database;
- health-check endpoint;
- local containerized web service.

## 2. Release pipeline

~~~mermaid
flowchart LR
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

**Editorial status:** Complete written DEV capstone specification for isolated deployment, monitoring, controlled failure, rollback/restore and incident review with a 100-point rubric. DEV01–DEV05 and live lab validation remain pending prerequisites.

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

# MOB05: Packaging, Signing, Mobile Release and Maintenance

**Module ID:** MOB05  
**Track:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB04](MOB04.md), [DEV05](DEV05.md)  
**Learner goal:** Build or fully specify one small mobile workflow and check its privacy, offline and runtime behavior.  
**Time:** 3–6 hours  
**Status:** Authored guide; live classroom and device execution pending.  
**Safety:** Use synthetic practice data, no unnecessary permissions, and do not expose release signing secrets.

## 1. What this lesson solves

The learner will produce a small mobile design or executable result with explicit functionality and error recovery. This lesson does not assume that a visually convincing screen is a working installed app.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Freeze learning features]-->B[Privacy and quality gates]
 B-->C{PWA or Android?}
 C-->D[Build/version and sign]
 D-->E[Fresh-device install test]
 E-->F[Release notes and rollback]
~~~

**Text alternative:** Begin with a user task and safe project, build a version with limited scope, inspect real results and errors, and do not claim successful deployment before actual testing.

## 3. Vocabulary

APK is an installable Android package; AAB is the App Bundle used for some store distribution; signing establishes app identity; version code is platform-ordered update value; release candidate is nearly complete; smoke test checks critical app flow.

## 4. Practical walkthrough

1. Choose output for fictional checklist: installable PWA first; native Android build only if distribution or platform capability truly requires it. Explain trade-offs in a decision table.
2. Freeze features: sample task list, local persistence, Reset confirmation, offline help, text labels. Write feature lock date for a practice release; do not keep adding unrelated functionality during QA.
3. Define release gate: source review, permissions, secrets, privacy, accessibility, functional tests, browser/device support and failure recovery.
4. For PWA check the web manifest with name, start_url, display mode and suitable icons; check reliable service-worker behavior, secure context requirements and actual browser install/launch behavior.
5. For Android distinguish APK vs AAB, application ID, signing keystore, debug vs release build and versionCode. A renamed ZIP file is not a valid APK.
6. Protect keystores and passwords: never commit a private signing key to GitHub, paste it into tutorials or send it in a chat log. Document responsible ownership and backup procedure.
7. On a permitted device test real installed build: start, toggle tasks, close/reopen, go offline, text zoom, Back navigation, denial of unnecessary permissions, update and uninstall.
8. Record environment: OS/API level, build tool, package version, artifact checksum and expected tests. A successful editor preview is not proof of device install.
9. If using any app store, verify current official account fees, target API policy, disclosure and review requirements from the provider. Do not invent approval or release dates.
10. Write user-friendly update notes, support route, error report, rollback criteria and maintenance schedule. A release can be delayed if the quality gate fails.
11. Provide PWA-only and Android-only result tables with PASS/FAIL/NOT RUN so learner can compare evidence honestly.

## 5. Guided variation

An APK appears in output folder but a phone reports installation failure. Write checks for signing, min SDK/API, ABI, corrupted file and conflicting package signature rather than renaming it.

## 6. Independent task

Prepare an Android/PWA release decision memo, ten smoke tests, signing/secret protection note and a versioning and rollback register for a practice offline checklist.

**Hand in:** Source or annotated plan, build/test instructions, answer and observed-versus-simulated checklist; sensitive configuration and credentials must not be submitted.

## 7. Model answer

A defensible release may remain PWA-only. Real Android readiness requires actually generated signed package, compatible device and verified install and launch.

## 8. Troubleshooting

APK invalid: inspect build and signing; PWA works only online: inspect cache; keystore exposed: incident response; app store rejects: inspect current store requirements.

## 9. Knowledge checks and answers

APK equals AAB? No. Is debug build suitable as final release by default? No. Can signing keys be public? No. Build success = install success? No. Must rollback be planned? Yes.

## 10. Rubric

| Criterion | Points |
| --- | ---: |
| Safe setup and terminology | 5 |
| Guided task or marked simulation | 5 |
| Changed-data independent exercise | 5 |
| Correct result and checks | 5 |
| Failure recovery and privacy | 5 |
| Accessibility and reproducibility | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Paper-only work cannot qualify as certified Android/PWA operation.

## 11. Offline and accessible method

Draw user screens and data transition on paper or use a basic HTML file on a permitted device. Ensure explicit labels, no sound/colour-only feedback, and record NOT RUN for tool operations that were not performed.

## 12. Next lesson and primary reading

**Next:** [MOB-C](MOB-C.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://developer.android.com/studio/publish

**Editorial status:** Instructions are authored, not a claim of testing against every Android release, browser, PC or school environment.

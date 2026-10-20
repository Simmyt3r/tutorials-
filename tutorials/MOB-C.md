# MOB-C: Capstone: Build and Validate a Small Offline Checklist App

**Module ID:** MOB-C  
**Track:** Mobile Application Development · Level 4 capstone  
**Prerequisites:** [MOB01](MOB01.md), [MOB02](MOB02.md), [MOB03](MOB03.md), [MOB04](MOB04.md), [MOB05](MOB05.md)  
**Learner goal:** Build or fully specify one small mobile workflow and check its privacy, offline and runtime behavior.  
**Time:** 8–12 hours  
**Status:** Authored guide; live classroom and device execution pending.  
**Safety:** Use synthetic practice data, no unnecessary permissions, and do not expose release signing secrets.

## 1. What this lesson solves

The learner will produce a small mobile design or executable result with explicit functionality and error recovery. This lesson does not assume that a visually convincing screen is a working installed app.

## 2. Diagram

~~~mermaid
flowchart LR
 A[User task and sketches]-->B[Local-first UI]
 B-->C[Persistent checked items]
 C-->D[Offline failure tests]
 D-->E[Accessible small-screen QA]
 E-->F[Safe PWA or Android package]
~~~

**Text alternative:** Begin with a user task and safe project, build a version with limited scope, inspect real results and errors, and do not claim successful deployment before actual testing.

## 3. Vocabulary

Capstone combines independent application planning, implementation and repeatable testing. Acceptance criteria define success. Release evidence is observed behavior of exact build on an environment, not screenshots of a design.

## 4. Practical walkthrough

1. Define user outcome: a learner sees three invented tasks, checks one, closes the app and reopens it with progress correctly retained without internet. No login, location or real school data is necessary.
2. Create a concise requirements table: show title and items; toggle done; display count; save locally; reset with confirmation; explain storage failure; support keyboard/text zoom.
3. Draw Home, Checklist and About/Help wireframes including empty, saved, offline and error states. Provide accessible labels and a clear Back route.
4. Model state as array of three items with stable IDs and booleans. Document schema version and how invalid stored values are recovered safely.
5. Choose the PWA route as default: static HTML/CSS/JS, manifest and a minimal service worker for public app shell; use IndexedDB or safe localStorage as appropriate for small no-sensitive-data list.
6. Implement or simulate persistence. If actual code runs, check first load, toggle, reload, offline reopen, disabled storage and cleared site data.
7. Build test table with at least twelve cases: first online, first offline, warmed offline, repeated clicks, storage denied, small viewport, text enlarged, keyboard order, Back, reset, service-worker update, clean install.
8. Make privacy review: no camera/contact/location permission; no copied authentication tokens or unneeded tracking, clear local-data deletion option.
9. For Android option, follow official current Capacitor/Android guidance and protect signing keys; a simple PWA capstone does not have to be an APK.
10. Record results as PASS/FAIL/NOT RUN with browser/device versions and actual evidence. Do not report installation unless a device installed and launched the packaged artifact.
11. Write README with usage, source folder, build/run instructions, limitation (uncached first offline visit), recovery and author/support contact appropriate to a fictional training case.
12. Present 5-minute demo: identify task, save, reopen, intentionally trigger error, show one correction. If no supported computer, submit full paper prototype but no implementation claim.

## 5. Guided variation

A storage write fails after the checkbox was visually ticked. Correct UI must change or mark unsaved rather than display Saved. Describe retry route.

## 6. Independent task

Build a second checklist for five fictional gardening tasks with accessible mobile UI, local persistence, offline handling and test register; submit source/output where actually implemented and honestly label missed steps.

**Hand in:** Source or annotated plan, build/test instructions, answer and observed-versus-simulated checklist; sensitive configuration and credentials must not be submitted.

## 7. Model answer

At least three task states remain correct after a verified restart; actual offline outcome requires a real warm-cache test. Documentation does not establish production authorization or app-store readiness.

## 8. Troubleshooting

State persists only until reload: verify storage; service-worker stale: update lifecycle; blank screen offline: fallback; unlabelled controls: semantic form; no signed package: label Android NOT BUILT.

## 9. Knowledge checks and answers

Can paper design prove offline? No. Is Back allowed to silently delete? No. Should app require contacts? No. What proves installed Android? Real install/launch. Why stable item ID? Reliable state.

## 10. Rubric

| Criterion | Points |
| --- | ---: |
| Requirements and user journey | 15 |
| Correct state and implementation plan | 20 |
| Offline and security handling | 20 |
| Accessibility and user tests | 15 |
| Build/verification evidence | 20 |
| Documentation and limitations | 10 |
| **Total** | **100** |

**Suggested mastery:** 80/100. Paper-only work cannot qualify as certified Android/PWA operation.

## 11. Offline and accessible method

Draw user screens and data transition on paper or use a basic HTML file on a permitted device. Ensure explicit labels, no sound/colour-only feedback, and record NOT RUN for tool operations that were not performed.

## 12. Next lesson and primary reading

**Next:** [MOB-T01](MOB-T01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://web.dev/learn/pwa/

**Editorial status:** Instructions are authored, not a claim of testing against every Android release, browser, PC or school environment.

# MOB04: Offline-First Mobile Behaviour, Privacy and Real Device Tests

**Module ID:** MOB04  
**Track:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB03](MOB03.md), [UX05](UX05.md)  
**Learner goal:** Build or fully specify one small mobile workflow and check its privacy, offline and runtime behavior.  
**Time:** 3–6 hours  
**Status:** Authored guide; live classroom and device execution pending.  
**Safety:** Use synthetic practice data, no unnecessary permissions, and do not expose release signing secrets.

## 1. What this lesson solves

The learner will produce a small mobile design or executable result with explicit functionality and error recovery. This lesson does not assume that a visually convincing screen is a working installed app.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Load app online]-->B[Cache permitted shell]
 B-->C[Go offline]
 C-->D[Read and edit local tasks]
 D-->E{Reconnect?}
 E-->|Yes|F[Authorize optional sync]
 E-->|No|G[Keep marked pending]
~~~

**Text alternative:** Begin with a user task and safe project, build a version with limited scope, inspect real results and errors, and do not claim successful deployment before actual testing.

## 3. Vocabulary

Service worker handles supported browser requests; Cache Storage stores permitted responses; IndexedDB stores structured browser data; cold start is first uncached use; warm start has previously stored assets; conflict is inconsistent edits across devices.

## 4. Practical walkthrough

1. Write the exact offline contract for a fictional checklist: once the app has been loaded successfully online, the user can view sample tasks and tick them offline. State that a never-installed app normally has no cached resources.
2. Draw cache inventory with three categories: app shell (HTML/CSS/JS), public static lesson images, private/authenticated data. Only the first two are candidates for a simple public static cache.
3. Distinguish persistent local checklist values from cached network assets. A service worker cache and localStorage/IndexedDB solve different problems.
4. Explain install/update/activate service-worker lifecycle. Updating files can leave an old version running until control changes; avoid assuming new UI loaded everywhere immediately.
5. Set error states: Offline but tasks available; Offline and first load impossible; Storage denied; Sync pending; Conflicting remote version. Never call pending server submission successful.
6. Plan tests: online first launch, airplane-mode reload, offline task edit, browser restart, no saved data, cache eviction, quota error, 200% text size, slow connection, and update mid-offline.
7. Explain that navigator.onLine is only a hint: even with Wi-Fi signal, API calls can fail. Actual success requires observing request outcomes.
8. Sketch safe sync queue entry with operation ID, task ID, intended state, version and retry count; the backend must deduplicate requests and authorize ownership.
9. Give example conflict: device A marks item complete while B marks incomplete offline. A sync strategy must resolve version conflicts visibly rather than quietly overwriting.
10. Choose hypothetical first-load budget of 300 KB compressed but label it a target pending network measurement. For battery/data-sensitive users reduce unnecessary media and polling.
11. Never store unrelated identity documents, secrets or personally sensitive records in an unprotected shared cache. Provide clear local deletion path and instructions.

## 5. Guided variation

A new phone opens an unvisited app while disconnected, and the app fails to launch. Separate a cold-start limitation from a previously loaded offline regression.

## 6. Independent task

Develop 12-case offline test matrix for a fictional agricultural reference PWA, with clear cached shell, confidential data policy, sync conflict example and unrun device tests.

**Hand in:** Source or annotated plan, build/test instructions, answer and observed-versus-simulated checklist; sensitive configuration and credentials must not be submitted.

## 7. Model answer

A working offline claim must distinguish warmed cache, persisted edits, first-time access and server synchronization. A proposed 300 KB budget is not a measured transfer size.

## 8. Troubleshooting

Stale service worker: inspect lifecycle; private API cached: remove/review; storage evicted: show recovery; duplicate sync: idempotency; offline indicator misleading: check actual fetch failures.

## 9. Knowledge checks and answers

Manifest guarantees offline? No. Network indicator proves API reachable? No. Can Cache Storage be evicted? Yes. Is pending sync complete? No. Why conflict rule? Avoid silent overwrite.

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

**Next:** [MOB05](MOB05.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://developer.chrome.com/docs/devtools/application

**Editorial status:** Instructions are authored, not a claim of testing against every Android release, browser, PC or school environment.

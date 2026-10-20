# MOB-T01: Chrome DevTools: Inspect Manifest, Service Worker and Offline Storage

**Module ID:** MOB-T01  
**Track:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB04](MOB04.md), [F07](F07.md)  
**Learner goal:** Build or fully specify one small mobile workflow and check its privacy, offline and runtime behavior.  
**Time:** 3–6 hours  
**Status:** Authored guide; live classroom and device execution pending.  
**Safety:** Use synthetic practice data, no unnecessary permissions, and do not expose release signing secrets.

## 1. What this lesson solves

The learner will produce a small mobile design or executable result with explicit functionality and error recovery. This lesson does not assume that a visually convincing screen is a working installed app.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Open authorized PWA]-->B[Application panel]
 B-->C[Manifest and installability]
 C-->D[Service worker scope]
 D-->E[Cache/Storage inspection]
 E-->F[Offline reload and notes]
~~~

**Text alternative:** Begin with a user task and safe project, build a version with limited scope, inspect real results and errors, and do not claim successful deployment before actual testing.

## 3. Vocabulary

DevTools Application panel presents manifest, service workers and site storage; Network panel can simulate connection quality; installability depends on browser/platform; service-worker control/scope matters.

## 4. Practical walkthrough

1. Use Chromium-based browser with developer tools and a **PWA you own or have instructor permission to inspect**. If none exists, use an instructor-approved public demo and do not mutate someone else's production data.
2. Open practice page, press F12 or use menu More tools → Developer Tools. In the tab menu choose Application panel; if hidden, find it via additional panels or command menu.
3. Open Manifest subpanel and record name, start URL, icons, display mode and any errors. A manifest being valid does not automatically mean a page works offline.
4. Open Service Workers subpanel. Record whether a worker is present, its controlling scope and activation state; a worker installed but not controlling current page can cause misleading conclusions.
5. Inspect Cache Storage entries for permitted static assets, and Storage/IndexedDB/localStorage for tiny fictional checklist data. Do not copy tokens or private records into screenshots.
6. Use Network offline emulation or the Service Worker offline checkbox with caution. Refresh a **previously loaded** practice page and test whether shell and saved tasks remain usable. Offline toggle alone cannot prove a clean first install works.
7. Check first-load-with-cache-cleared separately on a **disposable test origin**; data clearing can be destructive, so never clear real-user storage casually.
8. Inspect page loading errors and observe whether resource requests are served from cache versus network. Record paths and statuses, not unsupported assumptions.
9. Make change to a test asset/service worker, then observe update lifecycle. Explain why open tabs may keep an older controller until refresh.
10. Complete test log with manifest, service worker, offline reload, storage status, version, observations and corrective action. If using paper, label DevTools steps NOT RUN.

## 5. Guided variation

The manifest passes but offline reload fails. List service-worker control, cache policy, start URL and network requests to inspect next.

## 6. Independent task

Inspect an authorized small PWA and report five Application-panel findings, two offline tests, one storage permission/privacy concern and correct status of any unperformed test.

**Hand in:** Source or annotated plan, build/test instructions, answer and observed-versus-simulated checklist; sensitive configuration and credentials must not be submitted.

## 7. Model answer

A successful check distinguishes metadata, worker control, cached assets and actual offline behavior. Install prompt availability is environment-specific, not a universal promise.

## 8. Troubleshooting

Application panel hidden → More tools; no worker → registration/scope; offline works only open tab → test reload; cached private content → remediate; Storage clear damages real data → use test origin.

## 9. Knowledge checks and answers

Manifest equals offline caching? No. Where view worker? Application. Is offline checkbox enough? No. Should tokens be included in screenshots? No. Must use an owned/authorized app? Yes.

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

**Next:** [MOB-T02](MOB-T02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://developer.chrome.com/docs/devtools/application

**Editorial status:** Instructions are authored, not a claim of testing against every Android release, browser, PC or school environment.

# MOB-T02: Capacitor: Package a Built Web Checklist for Android

**Module ID:** MOB-T02  
**Track:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB05](MOB05.md), [MOB-T01](MOB-T01.md)  
**Learner goal:** Build or fully specify one small mobile workflow and check its privacy, offline and runtime behavior.  
**Time:** 3–6 hours  
**Status:** Authored guide; live classroom and device execution pending.  
**Safety:** Use synthetic practice data, no unnecessary permissions, and do not expose release signing secrets.

## 1. What this lesson solves

The learner will produce a small mobile design or executable result with explicit functionality and error recovery. This lesson does not assume that a visually convincing screen is a working installed app.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Working web build]-->B[Install Capacitor core/CLI]
 B-->C[Initialize config/webDir]
 C-->D[Add Android platform]
 D-->E[Build and sync]
 E-->F[Open Android Studio and verify]
~~~

**Text alternative:** Begin with a user task and safe project, build a version with limited scope, inspect real results and errors, and do not claim successful deployment before actual testing.

## 3. Vocabulary

Capacitor wraps a web app with native projects and bridges; webDir points to a built web folder; Android project is native source; sync copies built web assets and updates plugins; signing is separate from basic development.

## 4. Practical walkthrough

1. Work in an original **existing web project** with Node.js/npm and a build producing a directory such as dist. Use a permitted compatible PC and installed Android Studio only where supported. Do not do this in a live client repository without backup.
2. Verify package scripts and output directory. Build the web app successfully first; a development-server page is not the same as an exportable static build.
3. Follow the current official Capacitor docs for compatible package versions. The illustrative commands below must be executed only in the owned practice project:

~~~sh
npm install @capacitor/core @capacitor/cli
npx cap init
npm install @capacitor/android
npx cap add android
npm run build
npx cap sync android
npx cap open android
~~~

4. During init use a fictional app name and a legitimate unique reverse-domain-style training app ID that you control for the exercise. Confirm capacitor.config webDir matches actual built output directory; do not copy an arbitrary path.
5. Remember: npm run build is your project's build script and may have another name, or may be absent. If it fails, fix the web build before syncing.
6. Inspect the Android project created by add; do not delete native project as if always disposable. Platform configuration and plugin dependencies may now be maintained there.
7. After every meaningful web UI change, repeat build → sync android, otherwise the native project may contain stale web assets.
8. Open Android Studio only when SDK and platform prerequisites are installed. Run on a permitted compatible emulator/device, if available, and record actual runtime evidence separately from successful sync.
9. Review plugin permissions: the checklist needs none of contacts, microphone, location. Do not add plugins purely to make the app look native.
10. Protect signing keystores/passwords and any cloud API credentials. Test debug runs first; never claim Play publication or signed release just because Capacitor sync completed.
11. Keep source control changes (package lock, config and Android native files where appropriate), device test register and rollback notes. If machine cannot run Android Studio, leave build/launch NOT RUN.

## 5. Guided variation

The sync command says web assets directory is missing. Inspect webDir, project build command and actual compiled folder; rebuilding and syncing is the correct conceptual fix.

## 6. Independent task

Prepare a Capacitor plan for an invented three-item PWA, with initialization commands, webDir check, Android platform prerequisites, two permissions and five device smoke tests. Execute only on owned practice code.

**Hand in:** Source or annotated plan, build/test instructions, answer and observed-versus-simulated checklist; sensitive configuration and credentials must not be submitted.

## 7. Model answer

Correct sequence is a working web build followed by appropriate capacitor setup and sync. Successful sync is not equivalent to working APK installation or store readiness.

## 8. Troubleshooting

No package.json → start proper web project; webDir mismatch → inspect output; Android SDK missing → install supported tools if device allows; native files modified after sync → review carefully; secrets in repo → remove and rotate.

## 9. Knowledge checks and answers

What does webDir identify? Built web assets. Does cap sync compile a signed public APK? No. After web changes? Build then sync. Can any random ID be used for a production app? Need rightful unique identifier. Is Android Studio mandatory for conceptual learning? No.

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

**Next:** [MOB-T03](MOB-T03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://capacitorjs.com/docs/getting-started

**Editorial status:** Instructions are authored, not a claim of testing against every Android release, browser, PC or school environment.

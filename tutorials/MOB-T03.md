# MOB-T03: Android Studio: Emulator, Debug Build and Device Test Log

**Module ID:** MOB-T03  
**Track:** Mobile Application Development · Level 4  
**Prerequisites:** [MOB-T02](MOB-T02.md), [MOB05](MOB05.md)  
**Learner goal:** Build or fully specify one small mobile workflow and check its privacy, offline and runtime behavior.  
**Time:** 3–6 hours  
**Status:** Authored guide; live classroom and device execution pending.  
**Safety:** Use synthetic practice data, no unnecessary permissions, and do not expose release signing secrets.

## 1. What this lesson solves

The learner will produce a small mobile design or executable result with explicit functionality and error recovery. This lesson does not assume that a visually convincing screen is a working installed app.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Compatible SDK and Android Studio]-->B[Open authorized project]
 B-->C[Create virtual device]
 C-->D[Run debug app]
 D-->E[Inspect Logcat and UI]
 E-->F[Real-device validation and limits]
~~~

**Text alternative:** Begin with a user task and safe project, build a version with limited scope, inspect real results and errors, and do not claim successful deployment before actual testing.

## 3. Vocabulary

Android Studio is development IDE; SDK supplies platform/build tools; AVD is a virtual Android device; Gradle builds project; Logcat displays runtime logs; debug build differs from signed production release.

## 4. Practical walkthrough

1. Check official Android Studio hardware and virtualization requirements before installing. A low-end PC may not support efficient emulator; using a permitted physical device or paper test plan is valid fallback.
2. Open the owned practice Android project created by Capacitor or a template allowed by instructor. Wait for Gradle/SDK sync and record errors, not imagined success.
3. From Device Manager (or current equivalent) create an Android Virtual Device using a supported system image and a modest virtual hardware profile. Download system image only with appropriate internet/storage and authorization.
4. Start emulator and wait for boot. Confirm selected device API level and screen dimensions. Emulator resource usage may be high; reduce profile or use hardware device if safe.
5. Choose Run configuration and start a **debug** build of the fictional checklist. Debug signing is for development; it is not proof of compliant app-store release.
6. Observe app opens with sample tasks, allows one item to be ticked and survives app close/reopen if storage implemented. Note actual results separately from expected results.
7. In Logcat use app/process filtering, reproduce one deliberate harmless error (such as denied test network request) and note concise error type. Do not paste raw logs that may contain personal identifiers or secrets.
8. Test Back navigation, narrow display, text zoom and airplane-mode revisit after first app start. A screen recording from emulator is not necessarily proof behavior on physical phones.
9. Inspect optional APK output via approved build menu without claiming a signed release. Installability and store requirements depend on signature, min SDK and device.
10. Save device/API version, build variant, observed checks, errors, and a separate real-device validation plan. No real device results should be invented.

## 5. Guided variation

Emulator starts but app displays blank page after a web code change. Check whether web build and Capacitor sync were repeated, then inspect Logcat/loaded assets.

## 6. Independent task

Design six-step Android Studio debug test for a fictional checklist, including emulator setup, reinstall, data persistence, offline behavior, logging and physical device limitations.

**Hand in:** Source or annotated plan, build/test instructions, answer and observed-versus-simulated checklist; sensitive configuration and credentials must not be submitted.

## 7. Model answer

Actual debug testing requires a booted emulator/device and observed app behavior. Emulator success alone cannot claim hardware compatibility or signed store publication.

## 8. Troubleshooting

Virtualization disabled/unsupported → use compatible device or paper route; Gradle sync fails → inspect SDK/network/version; blank WebView → rebuild/sync and inspect logs; debug logs leak data → redact.

## 9. Knowledge checks and answers

What is AVD? Android virtual device. Does debug build equal store release? No. What is Logcat? Log messages. Emulator works equals all phones? No. Must SDK version be recorded? Yes.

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

**Next:** [NET01](NET01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://developer.android.com/studio/run/managing-avds

**Editorial status:** Instructions are authored, not a claim of testing against every Android release, browser, PC or school environment.

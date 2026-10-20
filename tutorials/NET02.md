# NET02: Operating Systems, Terminal Commands and Safe Permissions

**Module ID:** NET02  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET01](NET01.md), [I05](I05.md)  
**Outcome:** Explain and perform safe, repeatable networking and infrastructure tasks using fictional or authorized practice systems.  
**Time:** 3–6 hours  
**Status:** Written tutorial authored; classroom and real infrastructure execution pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart LR
 A[Identify OS and account]-->B[Make disposable folder]
 B-->C[Inspect paths/files]
 C-->D[Read access rights]
 D-->E[Safe edits]
 E-->F[Verify and clean own test files]
~~~

**Text description:** Begin with a permitted client or practice project, identify responsible components, make only scoped changes, verify failures/results and retain a recovery path.

## 3. Beginner vocabulary

**Operating system** manages hardware, processes and files; **shell** accepts commands; **current directory** is a working folder; **absolute path** starts at root/drive; **permission** governs read/write/execute; **administrator/root** is privileged access.

## 4. Guided practical from zero

1. Start with safety rule: **only** your own disposable practice folder. Never paste an unknown command from a forum, delete system directories or use administrative privileges merely to practice file navigation.
2. On Windows create a Documents/NetLab folder in File Explorer; on Linux create ~/NetLab using file manager or terminal. Put note.txt with synthetic text "practice only".
3. Open Command Prompt/PowerShell (Windows) or Terminal (Linux). Print current location: PowerShell Get-Location; Command Prompt cd; Linux pwd. Record actual environment and path without exposing a personal username in public screenshots.
4. List files using Windows dir or PowerShell Get-ChildItem; Linux ls -la. Explain why dotfiles may be hidden in normal file views.
5. Change directory with cd using your safe practice folder, and list again. Before any edit, verify you are in intended path.
6. Inspect permissions rather than modifying them blindly: Windows file Properties → Security/ACL or PowerShell Get-Acl; Linux ls -l. Explain read vs write vs execute and how inherited rights may matter.
7. Create a second safe note using your text editor and compare paths/filenames; rename only a practice copy, verifying content remains.
8. Discuss least privilege. Root/admin is powerful but unsafe for routine exploration; do not use chmod 777 as a universal fix and do not run arbitrary sudo commands.
9. Practice a permission-denied hypothetical: user cannot write in protected directory; correct response is choose owned path or seek proper authorization, not disabling system security.
10. Draft backup before cleanup; delete only named practice files after checking contents. A successful cleanup step must be observed, not assumed.

## 5. Guided variation

A learner gets Access denied saving into system folder. Show how to use a user-owned Documents folder and explain why admin elevation is inappropriate for this task.

## 6. Independent challenge

Create (or paper-plan) practice folder hierarchy reports/2026 and demo notes, show two safe directory commands, inspect permissions and explain a denied-write situation without escalating privilege.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

Correct submission distinguishes current directory and absolute paths and documents actual observations. Commands must target a disposable owned directory.

## 8. Faults and troubleshooting

Wrong directory → pwd/cd then retry; folder name contains spaces → quote path; access denied → use owned folder; unsafe chmod → reject; secrets in terminal history → redact.

## 9. Five questions with answers

What is shell? Command interpreter. What does pwd show? Current directory. Should every command run as root? No. Read and write same permission? No. Can commands delete real files? Yes, so check path.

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

**Next:** [NET03](NET03.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://ubuntu.com/server/docs

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.

# NET02: Operating Systems, Terminal Commands and Safe Permissions

**Module ID:** NET02  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [NET01](NET01.md), [I05](I05.md)  
**Outcome:** Navigate an owned disposable folder, copy and compare files, interpret permissions and recover from path/access errors without elevation.  
**Time:** 3–6 hours  
**Status:** Written tutorial with scoped local checks; classroom, Windows, browser and real infrastructure validation pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart TD
 A[Identify OS and account]-->B[Make disposable folder]
 B-->C[Inspect paths/files]
 C-->D[Read access rights]
 D-->E[Safe edits]
 E-->F[Verify and clean own test files]
~~~

**Text description:** Identify the OS/account, create a disposable owned folder, inspect paths and permissions, make safe edits, then verify only the intended test files were cleaned up.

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

### Exact disposable-file route

Choose **one** shell route below and use a new folder name if it already exists. Commands are for normal user accounts. Do not paste both routes into the same shell.

Bash on Linux/macOS (start from a user-owned folder):

```bash
mkdir netlab-practice
cd netlab-practice
pwd
mkdir -p reports/2026
printf '%s\n' 'practice only' > note.txt
cp note.txt reports/2026/note-copy.txt
mv reports/2026/note-copy.txt reports/2026/reviewed.txt
ls -l note.txt reports/2026/reviewed.txt
cmp note.txt reports/2026/reviewed.txt
```

PowerShell on Windows (start from a user-owned folder):

```powershell
New-Item -ItemType Directory -Path netlab-practice -ErrorAction Stop
Set-Location netlab-practice
Get-Location
New-Item -ItemType Directory -Path reports/2026
Set-Content -Path note.txt -Value 'practice only'
Copy-Item note.txt reports/2026/note-copy.txt
Rename-Item reports/2026/note-copy.txt reviewed.txt
Get-Acl note.txt
Get-Content note.txt
Get-Content reports/2026/reviewed.txt
```

Expected: original and renamed copy both contain `practice only`; Bash `cmp` produces no output and exit 0 for equal bytes. In PowerShell compare `(Get-FileHash note.txt).Hash -eq (Get-FileHash reports/2026/reviewed.txt).Hash`, which should print `True`. File encoding/newline defaults can differ between shells; compare copies from the same route, not a claimed universal digest.

Before cleanup, verify the current path, open both files and keep any required evidence. Remove only `reports/2026/reviewed.txt` (`rm reports/2026/reviewed.txt` in Bash, `Remove-Item reports/2026/reviewed.txt` in PowerShell). Verify `note.txt` still exists and the copied path does not. Leave folders/original in place until you choose to remove the disposable exercise. No recursive deletion or elevation is needed.

Permissions answer card: Unix file `-rw-r-----` means owner read/write, group read, others no listed rights; directories require execute/search permission for traversal, and ACLs/other controls may also apply. Windows ACL entries and inheritance are not a direct translation of three Unix mode groups. Read-only settings, root execution or a test on a privileged account do not prove an ordinary user is denied access. Record permission interpretation separately from actual access tests.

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



**Scoped verification (28 October 2026):** Executed supplied subnet calculations, Bash file copy/rename/compare and named-file cleanup, JSON restore plus changed-backup failure, portal generation/overwrite refusal, link/data/public-inventory checks, local HTTP responses and broken-link 404, separate-tree byte comparison and post-restore HTTP checks, and Git stage/branch/commit/revert. Checked fictional cost arithmetic, Python syntax and Markdown fences. Windows/PowerShell, browser layout/keyboard/accessibility, real DNS/TLS/router/cloud behavior, independent backup storage and learner handoff remain unverified. Local HTTP/content recovery is not production deployment or full RPO/RTO evidence.

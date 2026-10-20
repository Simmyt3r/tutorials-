# NET-T03: Linux Terminal: Safe Files, Processes and Service Logs

**Module ID:** NET-T03  
**Track:** NET practical network and operations tool lab · Level 4  
**Prerequisites:** [NET02](NET02.md), [NET04](NET04.md)  
**Outcome:** Safely inspect a network or local service and explain observations with no unauthorized operations.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Actual hardware/tool behavior and novice testing pending.  
**Security:** Only use owned/approved practice devices and data; redact IPs/secrets/identifiers from shared outputs.

## 1. Everyday problem and tool use

These labs teach diagnosis on a test system. A command listed in Markdown is not proof a device actually ran it; the learner must show observed results and retain a safe recovery route.

## 2. Diagram

~~~mermaid
flowchart LR
 A[User-owned sandbox]-->B[Create folder/files]
 B-->C[Inspect permissions]
 C-->D[View processes/logs safely]
 D-->E[Restore practice copy]
 E-->F[Clean up owned files]
~~~

**Text alternative:** Start with permitted environment, perform only read-only or scoped actions, inspect actual result, understand failures and record evidence without sensitive material.

## 3. Plain-language vocabulary

Shell runs commands; pwd shows working directory; ls lists files; chmod changes mode and can be dangerous if careless; ps lists processes; journalctl views systemd logs if authorized; tail displays last lines of a text log.

## 4. Beginner walkthrough

1. Launch a Linux VM or shell in an approved workspace. Work solely in a practice directory under your home; never copy-paste destructive instructions into a production server.
2. Run these commands after checking you're in your own shell:

~~~sh
mkdir -p "$HOME/netlab"
cd "$HOME/netlab"
pwd
printf 'practice only
' > note.txt
ls -l note.txt
cat note.txt
cp note.txt note.backup.txt
cmp note.txt note.backup.txt
~~~

3. Explain mkdir -p creates named safe directory; pwd confirms location; printf makes dummy file; cmp returns zero/quiet when contents match. If commands fail, do not invent successful output.
4. Inspect permissions with ls -l. Explain owner/group/other read, write and execute; do not recommend chmod 777 as general remedy and do not modify system-owned files.
5. Use ps -ef or ps aux in authorized terminal to inspect visible processes; process list may show command-line secrets, so redact before sharing screenshots.
6. Optionally view safe application log in a *practice file* with tail -n 5 note.txt. On a systemd lab journalctl --user may show user journal if enabled; never assume your account may view privileged system logs.
7. Simulate loss of note.txt by renaming it to note.missing.txt in the owned folder. Restore from note.backup.txt and verify with cmp. Do not delete any real production data to rehearse restore.
8. Write a command safety checklist: expected working directory, command scope, backup, minimum permission, observation, and whether any operation is reversible.
9. Clean up only disposable training artifacts when confirmed; avoid scripts that recursively delete broad folders such as home/root. Document paths and outcomes before cleanup.
10. Write a short runbook: view practice log, locate changed file, restore previous copy, test text and record responsibility.

## 5. Guided variation

An instruction says to run sudo chmod -R 777 /var/www. Identify why broad privileged permission changes are not a safe beginner fix.

## 6. Independent task

Create a user-owned three-file folder, inspect permissions, duplicate and compare one file, write a five-line sample log and show a safe restore. Provide evidence if actually executed.

**Submit:** command/procedure log, safe redacted output if executed, version and environment, expected-vs-observed checks, a text diagram alternative and a NOT RUN label for unavailable steps.

## 7. Answer key

The practice backup's content must match the source before and after restore. A saved copy alone does not prove recovery if comparison not performed.

## 8. Troubleshooting and safe recovery

Permission denied → use owned directory; copied file differs → compare/edit source; no journal → rely on practice log; path spaces → quote; command too broad → stop.

## 9. Review questions and answers

pwd does what? Prints path. ls -l? Lists details. Does root need to be used? Not for exercise. What does cmp compare? Files. Is 777 recommended everywhere? No.

## 10. Rubric (30 points)

| Criterion | Marks |
| --- | ---: |
| Tool boundaries and concepts | 5 |
| Guided or marked simulation | 5 |
| Independent variant | 5 |
| Correct evidence and interpretation | 5 |
| Error recovery and minimal privilege | 5 |
| Privacy, accessibility and clarity | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30. Paper task is not a verified network/tool operation.

## 11. Offline and low-resource route

Read mock outputs, diagram interfaces and perform arithmetic on paper. When packet capture, Docker or network access is disallowed, do not circumvent security. Use permitted instruction and label actual tool practice pending.

## 12. Next and official reading

**Next:** [NET-T04](NET-T04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://ubuntu.com/tutorials/command-line-for-beginners

**Editorial boundary:** These instructions are authored rather than actually executed against users' devices or services.

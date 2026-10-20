# OPS05: Records, Permissions, Backups and Confidentiality

**Module ID:** OPS05  
**Track:** Office Productivity & Digital Administration · L4  
**Prerequisites:** [OPS04](OPS04.md), [NET04](NET04.md)  
**Learning outcome:** Make a safe, inspectable office artifact and distinguish plans from real software actions.  
**Time:** 3–5 hours  
**Status:** Authored comprehensive Markdown. Named-platform and novice classroom validation pending.  
**Materials:** Fictional data, paper or approved account/editor; no actual customer information.

## 1. Familiar office problem

People depend on the correctness of office documents, schedules, messages and permissions. The exercise produces a small verifiable result instead of relying on a successful-looking screen.

## 2. Process diagram

~~~mermaid
flowchart LR
 A[Classify record]-->B[Set access and owner]
 B-->C[Version and preserve]
 C-->D[Backup separately]
 D-->E[Test restore]
 E-->F[Retain or dispose]
~~~

**Text alternative:** Identify purpose and authorized users; create a correct artifact; protect sharing; test output and backup if available; record corrections.

## 3. Key terms



## 4. Step-by-step guided practical

1. Create an entirely fictional set of files: public class timetable, internal meeting notes and restricted dummy application. Define Public/Internal/Restricted in a table, stating who can read, edit, share or delete each.
2. Set roles Admin, Staff, Viewer and Public; assign the minimum access needed. For a restricted form, Public must have none. Explain why a shared link is not equivalent to authenticated authorization.
3. Create a disposable folder OfficePractice/2026 with Public, Internal, Restricted and Archive; give files a descriptive purpose, ISO-date and version. File names must not expose real student identities.
4. Build an access-change register with requester, purpose, approver, expiry and revocation. A departing colleague's access is revoked while records and required audit evidence remain intact.
5. Write a backup matrix with source, separate destination, owner, retention, encryption or physical protection, latest test date and whether a restore was actually completed.
6. Perform a safe dummy restore: create a text document reading Practice only, copy to a separately protected folder, rename the original, restore and compare exact text. Record the actual result or NOT RUN.
7. Make an incident scenario: a restricted document was accidentally accessible by a public link. Revoke sharing, notify responsible owner, retain appropriate audit evidence and follow institutional incident policy.
8. Define retention-review dates by policy owner instead of inventing a universal statutory period. Show a logged end-of-life disposal approval; never erase a real record for this lab.
9. Complete ten checks: classification, owner, permissions, naming, version, backup independence, successful or unrun restore, expiry, link sharing, incident response.

## 5. Guided variation

A former worker still has access to internal minutes. Specify least-privilege revocation and a preserved change log, without deleting legitimate records.

## 6. Independent assignment

Create a register for six fictional office files with access/retention/backup controls and a one-file restore drill or paper procedure.

**Hand in:** Source or labelled paper plan, actual export/operation only if executed, an evidence table and a privacy and access-rights checklist.

## 7. Worked model answer

The correctly restricted application has no public visibility. A copied file is not proof of a working backup until an observed restore matches source.

## 8. Troubleshooting

Wrong public share -> restrict and escalate. Backup on same failed drive -> diversify. Unclear owner -> assign. Deleted audit trail -> preserve according to policy.

## 9. Five questions with answers

Least privilege? Minimum needed rights. Hard-to-guess link fully private? No. Copy equals tested restore? No. Ended staff access? Revoke. Should confidential records be uploaded to public Git? No.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Terminology and safe setup | 5 |
| Guided task or labelled simulation | 5 |
| Independent different scenario | 5 |
| Output correctness and real verification | 5 |
| Error recovery and traceability | 5 |
| Privacy, readability and permissions | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Only a real app action with checked output can demonstrate software operation.

## 11. Offline and accessibility route

Provide printed forms, usable headings and tables, a text description of diagrams and alternate access for learners without the provider account. Mark actual email/calendaring/sharing as NOT RUN when unavailable.

## 12. Next lesson and references

**Next:** [OPS-C](OPS-C.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guidance:** https://www.cisa.gov/secure-our-world/back-up-business-data

**Author QA:** Content was drafted; no external accounts or real people were used in this authoring step.

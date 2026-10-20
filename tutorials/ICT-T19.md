# ICT-T19: Device Storage and Backup: Copy, Restore and Verify Practice Files

**Module ID:** ICT-T19  
**Track:** Beginner Everyday ICT · Individual software practice  
**Prerequisites:** [I01](I01.md), [I05](I05.md)  
**Time:** 4–5 hours including independent assessment  
**Tool:** Android Files or Windows File Explorer  
**Cost/access:** Free/approved on-device capability where supported; menus, permissions, costs and backup scope vary by brand/version.  
**Learner outcome:** Use the stated tool on safe synthetic material and verify a repeatable result.  
**Status:** Authored Markdown. No device-specific execution or novice classroom pilot performed in this authoring commit.

## 1. Real-life need and why it matters

A lost device can take important notes with it. Learners must distinguish an extra folder on the same device from a recoverable backup stored elsewhere and prove that restoration actually works without resetting or erasing a real device.

## 2. Expected skills

1. Explain the tool and key terms in plain English.
2. Prepare an authorized private practice area.
3. Perform the complete guided task or accurately trace it on paper.
4. Check the result by reopening or restoring the right file.
5. Diagnose one error and demonstrate a safer recovery.
6. Complete a changed scenario independently with honest evidence.

## 3. Workflow diagram

~~~mermaid
flowchart TD
 A[Create three synthetic text files]-->B[Verify source content]
 B-->C[Copy to separate authorized destination]
 C-->D[Check copied files]
 D-->E[Restore one into new test folder]
 E-->F{Restored text matches exactly?}
 F-->|No|G[Inspect source, destination and versions]
 G-->C
 F-->|Yes|H[Record evidence and limitations]
~~~

**Text alternative:** Start with safe preparation, follow the capture/copy steps, inspect the result, and follow the correction branch if it does not satisfy the checks. No result can be recorded as performed if only read on paper.

## 4. Important words

| Word | Beginner-friendly meaning |
| --- | --- |
| Backup | Additional recoverable data copy |
| Restore | Recover file from backup into a working location |
| Internal storage | Storage inside a device |
| Separate destination | Different physical storage/account approved for backup |
| Verification | Opening and comparing backed-up files |
| Recovery limit | Failure the chosen backup does not protect against |

**Check:** Explain two of these words using the specific worked example.

## 5. Safe setup

Use synthetic objects/files on a personal or authorized device, create a private practice folder and make a note of the actual app/version if observed. Do not use real IDs, passwords, customer accounts, classmates' documents or photos of people. Read the official help if device UI labels do not match; do not assume every Android gallery or Windows file manager has the same interface.

## 6. Finished example: what you should achieve

Create three harmless notes under `ict-backup-lab`:

~~~text
file-a.txt → Practice A
file-b.txt → Practice B
file-c.txt → Practice C
~~~

**Expected:** three working originals, three copied files in a permitted different storage location, and a restored copy of file-b.txt that reads exactly `Practice B`. A duplicate folder on the same physical drive is an exercise in copying, **not** an adequate device-loss backup.

**Before beginning:** State the expected result and which part can be verified without internet access.

## 7. Guided practical

1. Use a computer or Android phone you have permission to operate. Do not use real student IDs, employee records, financial accounts or confidential notes.

2. Check free storage on device and destination. Do not click factory reset, disk format, unknown recovery options or system restore to practise file backup.

3. Create a new folder named `ict-backup-lab` in Documents or a safe equivalent location.

4. Create file-a.txt, file-b.txt and file-c.txt with the exact fictional one-line contents shown in the worked example.

5. Open each original and verify content before copying. Record the actual storage location.

6. Select a genuinely separate authorized backup destination such as a training USB drive or an approved cloud storage account. Check space, connectivity costs and access rules first.

7. Copy the three files; do not move them, so working originals remain in place.

8. Open each backup file at its destination and compare the text individually. Count three verified copies only if every one was inspected.

9. Create a new test folder named `restore-check` and copy file-b.txt back from the backup into it.

10. Open restored file-b.txt and compare with the original. Mark PASS only if contents match; otherwise document failure.

11. Change the original file-a.txt to `Practice A revised` *after* making the backup. Explain why the earlier backup still contains old text unless a new version is copied.

12. Review any built-in Android/Windows automatic backup controls as read-only where appropriate; don't enable cloud upload or change other people's settings without permission.

13. Explain that an extra copy on the same physical storage might help with accidental editing but not theft, hardware failure or major corruption.

14. Prepare a backup log with device, original/destination path, date, media separation, copied file count, restored-file observation and missing/untested protections.

**Observation table:**

| Action | Predicted | What actually happened | Outcome |
| --- | --- | --- | --- |
| Starting state | Correct practice environment | Enter after testing | PASS / FAIL / NOT RUN |
| Main operation | Example outcome | Enter after testing | PASS / FAIL / NOT RUN |
| Save or restore check | File/photo inspected | Enter after testing | PASS / FAIL / NOT RUN |
| Error recovery | Corrected safely | Enter after testing | PASS / FAIL / NOT RUN |

## 8. Guided changed example

Update file-a.txt after the first backup and keep both versions labelled by date. Explain what would happen if the old backup were restored over the newer working file.

Predict a correct result before trying, then compare with observation and identify the cause of any discrepancy.

## 9. Independent exercise

Create four synthetic study notes, copy them to a separate permitted storage location and restore one into a new test folder. Show file count, exact restored text, capacity observation and three failure scenarios. If no separate storage is available, record only a same-device copy exercise and mark disaster backup NOT VERIFIED.

**Hand in:** Original safe practice artifact or labelled paper version, a changed-data check, a text explanation of the diagram, and at least five predicted-versus-observed checks with actual execution status.

## 10. Model solution

A trustworthy backup exercise demonstrates preserved originals, an actual separate recoverable copy and a restored test file whose content matches. A same-drive duplicate is not sufficient against device loss; a factory reset is neither required nor appropriate.

Distinguish the *expected outcome* of the written example from an actually witnessed operation on a device. Where the tool is unavailable, retain conceptual learning but never certify an unperformed app task.

## 11. Common errors and recovery

| Problem | Likely reason | Safe corrective action |
| --- | --- | --- |
| Some files absent from backup | Incomplete selection/transfer | Copy missing items, then inspect all files. |
| Destination not writable | Permission or capacity restriction | Use approved alternate location; do not bypass restrictions. |
| Restored file has older version | Backup was not updated | Record version, select correct copy; do not overwrite blindly. |
| Learner wants device reset | Confusing restore testing with factory reset | Restore only a practice file to a new folder. |

Revisit [I01](I01.md), [I05](I05.md) where necessary; do not bypass privacy protections or destructive reset warnings.

## 12. Review questions and answers

1. **What is restore?** Recover a copy into usable working storage.

2. **Does same-drive duplication protect against theft?** No.

3. **Why open copies after transfer?** To verify data copied correctly.

4. **Should you reset a real device for this lab?** No.

5. **Can automatic cloud backup include every file by default?** Not guaranteed; check actual service and restore.

## 13. Final mini-project

Teach a fictional first-time smartphone user to do this activity using a device-safe practice scenario. Change all example file names or photographed objects, include an accessibility alternative and write three checks a tutor can perform to judge success. No real person's private files or images are needed.

## 14. Assessment rubric (30 marks)

| Evidence | Marks |
| --- | ---: |
| Correct purpose and vocabulary | 5 |
| Authorized setup and privacy | 5 |
| Step-by-step guided task or labelled simulation | 5 |
| Changed-data independent task | 5 |
| Verified output and safe recovery | 5 |
| Accessible and well-organized explanation | 5 |
| **Total** | **30** |

Suggested threshold: 24/30 with mandatory privacy safeguards. Written conceptual success does not automatically mean verified tool use.

## 15. Offline/accessible route

Draw two storage locations, three filenames and arrows for copy and restore. Explain one failure the plan covers and two it does not. Label device operation NOT RUN.

Learners may use large print, typed description or permitted assistive communication. The task should not depend on sharing personal data or buying a subscription.

## 16. References and truthful status

**Prerequisites:** [I01](I01.md), [I05](I05.md)  
**Official help:** https://support.microsoft.com/windows  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · [TODO](../TODO.md)

- [x] Authored complete example, relevant diagram, text alternative, clear steps, changed-data task, model answers and rubric.
- [ ] Executed and checked on a named supported phone/PC model.
- [ ] Novice classroom testing, accessibility verification and reviewer approval.

**Important:** This is authored Markdown, not a claim of tested third-party UI behavior.

# ICT-T18: Password Managers and Multifactor Authentication: Protect a Practice Account

**Module ID:** ICT-T18  
**Track / level:** Everyday ICT · individual practical software lesson, Level 1 with guided support  
**Prerequisite lessons:** [I04](I04.md), [I10](I10.md)  
**Audience:** True beginners who can identify basic controls, or learners using the printed alternative  
**Estimated time:** 4–6 hours with independent practice  
**Required tool:** An approved password manager plus an account's security-settings demonstration (use only your own or explicitly authorized account/device)  
**Cost and access:** The source lesson is free; actual tool use may require a supported device, account, data or provider-specific access. Check current official guidance.  
**Outcome:** Complete the named practical, explain the controls, detect mistakes and verify the result without compromising privacy.  
**Lesson status:** Authored Markdown, not independent novice-tested and not executed in a live named-tool session.  
**Last verified tool version:** NOT TESTED. Provider settings and UI labels change.

## 1. The everyday problem and the finished result

Passwords can be stolen, reused or guessed. A password manager helps create and store unique secrets, while multifactor authentication adds a separate check. Neither tool guarantees safety if a learner hands over a code in response to a scam.

**At the end:** You should have the practice artifact described in section 6, an independent changed-data example, and an honest test log. The sample outputs are **expected**, not claims of actual execution.

## 2. Skills you must be able to demonstrate

1. Recognize the software's purpose and at least five important words.
2. Prepare an appropriate private training environment.
3. Follow each guided action, predicting key outcomes before clicking.
4. Check actual saved results rather than assuming a button press succeeded.
5. Recover safely from at least one mistake and explain an offline alternative.
6. Apply the skill to different fictional information without copying blindly.

## 3. Process diagram

~~~mermaid
flowchart TD
 A[Choose authorized practice account]-->B[Check manager authenticity and privacy]
 B-->C[Generate strong unique password]
 C-->D[Save only in approved vault]
 D-->E[Review available MFA settings]
 E-->F[Enable MFA only when safely authorized]
 F-->G{Recovery route documented privately?}
 G-->|No|H[Do not alter real account; use mock plan]
 G-->|Yes|I[Test own account and securely retain recovery]
~~~

**Text alternative:** Begin with the safe preparation step and follow the arrows in order. Where a decision appears, use its labelled paths to choose correction or completion. The exact actions and resulting evidence are given in section 7. If a digital action was not performed, its observed state remains NOT RUN.

## 4. Beginner glossary

| Word | Plain-English meaning |
| --- | --- |
| Password manager | Encrypted vault for unique login credentials |
| Master password | Secret used to unlock some password vaults |
| MFA | Additional authentication factor beyond a password |
| Authenticator | App or device that generates or approves a login check |
| Recovery code | Backup way to regain an account when an MFA device is unavailable |
| Phishing | Deceptive attempt to obtain credentials or codes |

**First checkpoint:** Define two words in your own language or plain English and point out where they occur in the sample task.

## 5. Before opening the software

Only use original fictional material, your own device or an authorized classroom device. Prepare a practice folder or a paper worksheet labelled `ict-t18-practice` where applicable. Do not enter real passwords, OTPs, NINs, private student details, financial data, phone numbers or sensitive images into classroom exercises. Check device/version restrictions and take a no-data alternative when needed.

**Access note:** The guide is not evidence that all app features are free or available in every region or on every OS. Use current official documentation or the installed interface to confirm important controls.

## 6. Full worked example and expected result

**Fictional account inventory, never real passwords:**

| Service | Password status | MFA status | Recovery status |
| --- | --- | --- | --- |
| Practice Portal A | Unique: NOT TESTED | Offered: UNKNOWN | UNKNOWN |
| Practice Portal B | Reused: simulated problem | NOT CONFIGURED | NOT CONFIGURED |

**Example strong-secret rule:** Use the manager's password generator, favor a long random unique password and never copy the result into assignment screenshots, public notes or a classroom chat. The sample text `DEMO-NOT-A-PASSWORD` must never be used to secure a real account.

**Before you try:** Tell a partner what successful completion would look like, where it would appear, and one mistake that would invalidate the result.

## 7. Detailed guided practice

1. Review [I04](I04.md) for account/password basics and [I10](I10.md) for phishing. Work only in your own account or an authorized training environment.

2. Identify an official, trusted password manager supported on your device. Check vendor authenticity, supported OS, costs and whether any cloud-sync is involved.

3. Discuss a safe vault unlock method: a long memorable unique master password where required, a suitable approved device authentication method and a recovery plan; never reveal the unlock secret to an instructor.

4. Open a *practice-only* empty vault or a trainer-controlled demonstration without real credentials. Locate the new-item or password-generator interface.

5. Generate a long random password for a fictional entry labelled Practice Portal A. Do not speak, print, screenshot or paste the generated secret into course materials.

6. Save the dummy entry. Lock the vault, then unlock with authorized local controls to show that the item can be retrieved by its owner.

7. Check the vault entry's service URL and name. Explain why a mismatched website or suspicious autofill prompt should be treated carefully rather than approved blindly.

8. On a trusted account you personally own, **inspect** security settings for MFA types (authenticator, passkey/security key, recovery codes). Do not change an important account without knowing the consequences and recovery options.

9. If authorized and able to recover the account, configure a supported MFA method through official settings; otherwise prepare a paper-only plan and record ENABLE MFA NOT RUN.

10. Explain why authenticator codes, push approvals and recovery codes must never be shared even with somebody claiming to be support staff.

11. Where safe, verify a legitimate login challenge and recovery options on your own account. Do not simulate losing a recovery device or lock yourself out to complete a lesson.

12. Write a private evidence log that records only feature names and PASS/FAIL/NOT RUN, never passwords, OTPs, seed strings, QR enrolment codes or recovery codes.

13. Finish with a phishing role-play: a fictional 'support agent' asks for a one-time code. Refuse and verify through an independently obtained official channel.

**Your own evidence table:**

| Check | Expected | Observed (never invent) | Status |
| --- | --- | --- | --- |
| Authorized setup | Correct safe location/account | Leave blank until attempted | PASS / FAIL / NOT RUN |
| Basic example | Section 6 outcome | Leave blank until attempted | PASS / FAIL / NOT RUN |
| Fault/boundary case | Safe rejection or correction | Leave blank until attempted | PASS / FAIL / NOT RUN |
| Save, reopen or exit | Finished artifact verified | Leave blank until attempted | PASS / FAIL / NOT RUN |
| Privacy/accessibility | No unsafe exposure; usable alternative | Leave blank until attempted | PASS / FAIL / NOT RUN |

## 8. Guided changed-data practice

Imagine a learner already uses one password for three fictional sites. Design a unique-per-site migration order and an MFA recovery plan without writing any secrets or turning off protections.

1. Write your prediction before changing anything.
2. Perform the new version only in the same permitted scope.
3. Compare the expected and observed result; explain any discrepancy.

## 9. Independent learner assignment

Produce a safe account-security checklist for a fictional student portal: unique password, vault protection, MFA selection, backup/recovery plan, stolen-device response and a phishing warning. If using real tools, demonstrate only the configuration status and omit secret values.

**Submit:** The original practice artifact (if safely shareable), a short explanation, an independent modified example, a text alternative for the diagram, five checks with actual PASS/FAIL/NOT RUN states, and a privacy note. Screenshots are optional and must be real and free of secrets.

## 10. Worked answer and expected checks

A correct plan selects unique generated passwords stored in an approved vault, uses MFA appropriate to the account, retains recovery methods privately and never gives a code to unsolicited support. A password manager's existence is not proof that all accounts use unique passwords. Recovery must be considered before enabling MFA.

**Evidence standard:** A successfully followed paper plan does not certify actual operation of An approved password manager plus an account's security-settings demonstration. A real skill badge requires an observed tool-specific result and appropriate supervision/authorization.

## 11. Common mistakes and safe fixes

| Problem | Why it can happen | Recovery |
| --- | --- | --- |
| Vault screenshot exposes secret | Password field or QR/recovery content captured | Delete unsafe evidence; redact only safe metadata and rotate exposed secrets if necessary. |
| MFA prompt seems unexpected | Possible attacker-initiated login | Decline prompt and review account activity from official route. |
| Recovery method unavailable | Account lockout risk | Do not enable new real MFA until a viable approved recovery plan exists. |
| Browser autofill on unfamiliar site | Lookalike site or mismatched origin | Stop and verify domain independently. |

**Prerequisite recovery:** Revisit [I04](I04.md), [I10](I10.md) if you cannot distinguish files, accounts, safe links or other core concepts.

## 12. Knowledge questions with answers

1. **What does a password manager do?** Stores distinct login secrets in an approved vault.

2. **Is MFA a second password always?** No; it can use a device, key, authenticator or passkey.

3. **Can an instructor ask for an OTP?** No.

4. **Should recovery codes be in a public screenshot?** Never.

5. **Does autofill prove a website is trustworthy?** No.

## 13. Mini-project with a different audience

A fictional learning centre serving both Android-only and desktop learners needs a version of this workflow. Draft one accessible instruction sheet that identifies the learner's goal, the minimum permissions, a no-data alternative, three observable success checks and a safe response to one error.

## 14. Assessment rubric: 30 points

| Performance | Marks |
| --- | ---: |
| Explains tool and relevant words | 5 |
| Uses safe, approved setup and sample data | 5 |
| Completes guided steps or labels simulation accurately | 5 |
| Independently transfers skill to changed example | 5 |
| Records expected, observed, errors and recovery | 5 |
| Accessible and responsible learner handover | 5 |
| **Total** | **30** |

**Suggested mastery threshold:** 24/30. Important permission and data-safety failures block certification regardless of numerical score. A paper-only route builds conceptual readiness but does not prove named-tool competence.

## 15. Printable and low-connectivity alternative

Draw account → password manager → sign-in factor → secure recovery pathway. Record a response to a fake support request for an OTP. No real credentials are needed.

Explain diagrams through words as well as pictures. Learners can give oral, written or assistive responses. Device ownership, literacy stage or disability should not automatically exclude someone from understanding the skill.

## 16. Useful reference and honesty about verification

**Prerequisites:** [I04](I04.md), [I10](I10.md)  
**Official reference:** https://www.cisa.gov/secure-our-world/use-strong-passwords  
**Curriculum:** [Tutorial graph](../tutorial%20graph.md) · **Progress:** [TODO](../TODO.md).

- [x] Complete example, detailed instructions, accessible diagram explanation, variation, independent task, answer key, troubleshooting and rubric written.
- [x] Synthetic/safe classroom cases chosen.
- [ ] Tested against actual current named-software screens.
- [ ] Verified with a consenting first-time learner and accessibility review.
- [ ] Formal teaching reviewer sign-off.

**Publication boundary:** This lesson is authored Markdown. Neither actual user-account changes nor observed device results are claimed.

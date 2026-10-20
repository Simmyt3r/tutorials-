# SEC-T03: OWASP Juice Shop on an Isolated Local Lab

**Module ID:** SEC-T03  
**Track:** Cybersecurity · Level 4 practical  
**Prerequisites:** [SEC04](SEC04.md), [SEC-T01](SEC-T01.md)  
**Outcome:** Produce a reliable practice artifact and independently verify its result.  
**Estimated learning time:** 4–6 hours including practical and independent task.  
**Primary tool:** Docker and official Juice Shop on localhost.  
**Cost:** No paid tool required where a paper or free alternative is provided.  
**Evidence status:** Authored Markdown; real novice and current-platform testing NOT RUN.

## 1. Why this matters

A school, digital cafe or community office needs clear instructions and safe workflows. An impressive-looking diagram is not a substitute for something a real beginner can perform and verify.

**Finished example:** Correct lab plan names loopback origin and five defensive questions. No vulnerability or scan outcome is claimed unless authorized, observed and recorded.

A learner who completes this lesson can explain the purpose in plain English, follow a safe example, inspect the result, recover from a common error and attempt the changed problem independently.

## 2. Words to know

| Term | Beginner meaning | Example |
| --- | --- | --- |
| Prerequisite | Something needed before starting | Authorized device and earlier lessons |
| Input | Information entered into a task | A fictional filename |
| Expected result | What should happen if steps work | Correct file or settings state |
| Verification | Checking the actual output | Reopen or inspect |
| Evidence | Record of what really occurred | Observed PASS, FAIL or NOT RUN |
| Recovery | A safe route after an error | Check path and retry |

**Learning bridge:** Before beginning, review [SEC04](SEC04.md), [SEC-T01](SEC-T01.md) if any term or operation is unfamiliar. Written prerequisite lessons do not by themselves prove mastery.

## 3. Workflow diagram

~~~mermaid
flowchart LR
  A["Set practical outcome"]
  B["Check owner and prerequisite"]
  C["Perform small authorized step"]
  D["Inspect and correct result"]
  E["Record evidence and limitations"]
  F["Practice independently"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text alternative:** 1. Set practical outcome; 2. Check owner and prerequisite; 3. Perform small authorized step; 4. Inspect and correct result; 5. Record evidence and limitations; 6. Practice independently. Draw the six labels on paper and explain where a failed check returns to the earlier step.

## 4. Setup and safety

Prepare an owned folder called `practice-sec-t03`, a paper worksheet or the approved tool: **Docker and official Juice Shop on localhost**. Check supported device requirements and the actual app version; neither account access nor software operation is claimed until observed. Use only fake data or clearly permitted test accounts. Do not reveal passwords, recovery codes, personal documents or identifying logs.

## 5. Guided hands-on activity

**Challenge:** Complete the example below while annotating each checkpoint.

1. Confirm machine ownership, isolation scope and official image source.

2. Record allowed target as 127.0.0.1:3000 only.

3. Check Docker running and note actual version or NOT RUN.

4. On approved machine use docker run --rm -p 127.0.0.1:3000:3000 bkimminich/juice-shop.

5. Visit http://127.0.0.1:3000 only from own device.

6. Sketch browser-to-app-to-storage trust boundaries.

7. List questions on authorization input session errors logging.

8. Record categories as hypotheses not confirmed vulnerabilities.

9. Stop lab with Ctrl+C and check service unavailable.

10. Document safe shutdown and never expose training app to public network.

**Pause and teach back:** Explain what would go wrong if the verification step were omitted. Have a classmate identify one permission or privacy concern before proceeding.

## 6. Model solution and checking table

Correct lab plan names loopback origin and five defensive questions. No vulnerability or scan outcome is claimed unless authorized, observed and recorded.

| Check | Expected | Evidence state |
| --- | --- | --- |
| Setup | Safe owned environment available | PASS / FAIL / NOT RUN |
| Guided task | Matches worked example and correct scope | PASS / FAIL / SIMULATED |
| Error correction | Original preserved and corrected state checked | PASS / FAIL / NOT RUN |
| Independent task | Changed scenario completed without coaching | PASS / FAIL / NOT RUN |

Do not copy PASS into the table by default. Paper work earns conceptual credit; tool proficiency requires actual execution.

## 7. Independent exercise

Plan a five-computer training classroom lab with isolation, consent, owner, shutdown and evidence retention.

Submit a self-contained result: task statement, source or paper diagram, instructions you followed, independent changed-data outcome, error handling, version/account limitations, and the four-row evidence table with actual states.

**Solution guidance:** An acceptable answer follows the stated outcome, labels all unverified steps, uses safe fictional inputs and can be checked by another learner from the artifact alone. Avoid asserting that a security control or user study was validated without real evidence.

## 8. Troubleshooting

- **Tool or menu unavailable:** Inspect official documentation and your observed version; continue on paper and mark tool test NOT RUN.
- **Different result:** Preserve the original, check input and permissions, retry only on a safe sample, and record the observed difference.
- **Unclear instruction:** Restate the expected screen or file in plain words, provide keyboard/text alternatives and test a different example.
- **Unauthorized system or real private information:** Stop and ask the responsible owner. Do not bypass controls for practice.
- **No evidence:** State SIMULATED or NOT RUN rather than inventing screenshots, terminal outputs, approvals or learner participation.

## 9. Questions with answers

1. **What makes this tutorial a practical lesson?** It states a demonstrable artifact and a different-data independent exercise.
2. **How should an unexecuted tool action be recorded?** NOT RUN.
3. **Why use fiction or dummy inputs?** To avoid exposing real people while learning.
4. **What does a passing self-check not prove?** That every software version, novice or production environment behaves identically.
5. **Why keep the original before revision?** It helps recovery, comparison and a trustworthy change history.

## 10. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Understands purpose, terms and prerequisites | 5 |
| Uses a safe setup and explains diagram | 5 |
| Performs guided steps logically | 5 |
| Completes changed-data independent task | 5 |
| Detects and explains mistakes / privacy risks | 5 |
| Records reproducible results and limitations | 5 |
| **Total** | **30** |

**Mastery target:** 24/30 without unsafe unauthorized action. Assess actual named-tool skill separately from a paper simulation.

## 11. Offline and accessibility

Use printable large-text instructions, diagram prose, plain-text filenames and observed task evidence rather than screenshots alone. A phone-only learner can complete paper or supported equivalent practice, but must not be certified as having operated unavailable desktop software. Facilitate demonstration → shared attempt → independent changed example → feedback.

## 12. Next and official documentation

**Next:** [SEC-T04](SEC-T04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md)  
**Reference:** https://pwning.owasp-juice.shop/companion-guide/latest/

**Quality gate:** Written lesson exists. Independent novice trial, tool-version QA, accessible-device QA and any external system verification remain pending.

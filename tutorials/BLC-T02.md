# BLC-T02: Hardhat 3: Test a Counter Contract on a Local Development Chain

**Module ID:** BLC-T02  
**Track:** Blockchain · practical software lesson  
**Audience:** Beginners who completed prerequisites; no unexplained tool navigation assumed  
**Prerequisites:** [BLC-T01](BLC-T01.md), [BLC03](BLC03.md), [SDE-T02](SDE-T02.md)  
**Practical outcome:** Produce and verify a specific training artifact using Node.js, Hardhat 3, local Hardhat development environment, or clearly mark unavailable software as NOT RUN.  
**Estimated lesson time:** 4–6 hours including demonstration, guided work and independent task  
**Primary tool:** Node.js, Hardhat 3, local Hardhat development environment  
**Cost / access:** Free/local/paper alternative where possible; check current plan, supported OS and login eligibility before real use.  
**Written status:** Authored tutorial; named tool and novice classroom validation **NOT RUN**.  
**Safety:** Use only in-process Hardhat simulation or a loopback-only local development node with **no wallets holding value**, no public keys/secrets in commits, and no public RPC or real transaction.

## 1. First, understand the problem

A PracticeCounter begins at 0, increases by 1, and never handles cryptocurrency or student funds.

**Show the finished example:** At initial state the counter should equal 0; after two increments it should equal 2. Hardhat tests are local automated checks, not an audit or live blockchain deployment.

Learners should be able to point at the expected result before opening a program. A plausible picture, automatic success message or fluent explanation is not proof of a correct or safe outcome.

## 2. Learning goals

After the lesson, the learner can:

1. Explain what the named software is for using ordinary words.
2. Identify the practice input, requested result and permissions.
3. Follow the guided steps in the intended order.
4. Check the output against an independent hand calculation, input sheet or test table.
5. Reproduce the skill with a different example and document two ways it could fail.

**If stuck:** Review [BLC-T01](BLC-T01.md), [BLC03](BLC03.md), [SDE-T02](SDE-T02.md) before repeating the guided task.

## 3. Task flow and accessible process diagram

~~~mermaid
flowchart LR
    A["State safe outcome"]
    B["Open one named tool"]
    C["Enter synthetic practice data"]
    D["Perform guided task"]
    E["Compare to independent result"]
    F["Document error and handover"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
~~~

**Plain-text explanation:** 1. State safe outcome; 2. Open one named tool; 3. Enter synthetic practice data; 4. Perform guided task; 5. Compare to independent result; 6. Document error and handover. All important meaning appears in text as well as the chart.

**Everyday analogy:** A mechanic identifies a customer's actual problem before replacing a part. Similarly, a software learner defines the correct output and inspects the smallest safe test before assuming their result is valid.

## 4. Vocabulary

| Term | Beginner meaning | Example |
| --- | --- | --- |
| Tool | The program used to complete one task | One named application |
| Practice data | Invented example used in class | Fictional customer or values |
| Checkpoint | Observable outcome to verify | A saved file or formula |
| Evidence | What actually happened | PASS, FAIL, SIMULATED, NOT RUN |
| Variation | New data proving understanding | Changed quantities or names |
| Recovery | Safe response to an error | Undo, verify source, retry |

**Think first:** Explain why the sample data must be invented or explicitly authorized, and why an exercise completed on paper cannot be graded as real tool execution.

## 5. Prepare an honest workspace

- Use a personal or instructor-owned folder named `practice-blc-t02`.
- Review the official source and actual installed version of **Node.js, Hardhat 3, local Hardhat development environment**. Do not guess a menu, license, price or supported platform.
- Use the described fake people, requests, prices and filenames only. Do not leak identity documents, client records, employer data, tokens or authentication credentials.
- If the program is unavailable on a learner's device, do the diagram/arithmetic/worksheet route and record **NOT RUN** for the software. Concept learning and practical certification are separate.
- Follow the topic safeguard: Use only in-process Hardhat simulation or a loopback-only local development node with **no wallets holding value**, no public keys/secrets in commits, and no public RPC or real transaction.

## 6. Guided practical: watch, follow, then repeat

**Target result:** At initial state the counter should equal 0; after two increments it should equal 2. Hardhat tests are local automated checks, not an audit or live blockchain deployment.

### Step 1: Prepare the goal

Confirm the computer belongs to you and no real wallet, public RPC endpoint, private key or fund-bearing chain will be used.

**Expected checkpoint:** Write down exactly what fictional outcome should be produced.

### Step 2: Check the practice data

Check the installed Node.js version. The current Hardhat 3 getting-started guide specifies Node.js 22.13.0 or newer; verify current official requirements before installation.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 3: Locate tool or menu

Create a separate empty folder hardhat-counter-lab and open a terminal inside it. Keep this folder outside any real contract project.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 4: Create first result

Run npx hardhat --init and accept an appropriate official default example in the sandbox. Record any dependency or installer failures instead of bypassing security prompts.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 5: Continue the calculation

Inspect the generated package.json, hardhat.config.ts, contracts/, test/ and sample example files. Explain what is application code versus test code.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 6: Check the intermediate state

Run npx hardhat --help, then npx hardhat test using only the project's local development setup; note the actual result and installed Hardhat version.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 7: Try an error case

Create a practice counter contract with an increment function or adapt the generated example, avoiding transfers, token minting, payable functions or live-network configuration.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 8: Validate the output

Define expected tests: initial value 0; after one increment 1; after two increments 2. Use the current Hardhat project's generated test style and official test guide.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 9: Save or inspect evidence

Add an independent boundary test for an unimplemented decrement: state that it must not be callable until explicitly coded and tested. Do not invent a revert observed.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 10: Prepare handover

Review generated test summary, failed assertions and runtime log, then stop local process. Note if no test actually ran.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 11: Repeat safely

Record one-page threat checklist: role restrictions, integer semantics, denial of service, unsafe public deployment, dependency versions and absence of formal audit.

**Expected checkpoint:** Record whether this happened: PASS, FAIL, NOT RUN or SIMULATED.

### Supporting code exercise

~~~text
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;
contract PracticeCounter {
    uint256 public value;
    function increment() external { value += 1; }
}
~~~

This sample is provided as source to inspect and run only on an authorized practice computer. No claim is made that an installed framework, editor, wallet or external service was executed by writing it.


## 7. Guided variation and model explanation

In pairs, change *one* numerical input, object name or procedure step and predict the new result **before** pressing Run or Save. The partner should compare your expected result with the original task. Repeat once with a deliberately invalid input and explain the safe response.

**Model solution for the main example:** At initial state the counter should equal 0; after two increments it should equal 2. Hardhat tests are local automated checks, not an audit or live blockchain deployment.

### Evidence table

| Check | Expected | Observed or simulated | State |
| --- | --- | --- | --- |
| Account/device authorization | Approved practice scope | Learner fills in | PASS / NOT RUN |
| Input/data accuracy | Matches example and allowed types | Learner fills in | PASS / FAIL |
| Output correctness | Agrees with model answer | Learner fills in | PASS / FAIL / SIMULATED |
| Recovery | Safe and reversible | Learner fills in | PASS / FAIL / NOT RUN |
| Independent task | Changed data completed without hints | Assessor fills in | PASS / FAIL / NOT RUN |

## 8. Independent task: prove transfer

**Your challenge:** Create a separate CounterByTwo toy contract with initial value 0 and addTwo function. Plan automated assertions 0,2,4, and an invalid attempt to call a nonexistent transfer method.

**Expected answer/checking guide:** Expected values are 0, 2 and 4. A nonexistent method should not produce a valid on-chain operation; do not fabricate an exception type not observed.

**Submit:** Original and modified practice data, source file or paper alternative, labelled process diagram, evidence table, independent answer, short error note, and actual version only if observed. Use explicit **NOT RUN** for absent live operations.

## 9. Troubleshooting and ethics

| What went wrong | Check | How to recover |
| --- | --- | --- |
| Tool does not start or login not permitted | Supported OS/account/plan | Use paper equivalent; mark tool NOT RUN |
| Value or label is wrong | Input and formula/logic | Recalculate independently; correct safe copy |
| Unexpected interface / menu missing | Current official version guide | Record actual UI, do not invent button clicks |
| Lost practice work | Save path/versioned backup | Reopen saved source; restore disposable copy |
| Permission or privacy issue | Owner, data and sharing settings | Stop and obtain authorization |
| Missing evidence | Screenshots or logs never captured | Mark not observed, never fake success |

**Additional safety reminder:** Use only in-process Hardhat simulation or a loopback-only local development node with **no wallets holding value**, no public keys/secrets in commits, and no public RPC or real transaction.

## 10. Knowledge questions and answers

1. **What is the practical outcome?** A small, independently checked artifact described at the beginning.
2. **Why use changed data?** It detects copying without understanding.
3. **What proves a software action occurred?** A truthful observation or artifact, not a planned set of instructions.
4. **What if the app is unavailable?** Use the paper route and keep tool proficiency unclaimed.
5. **What must not be shared?** Any confidential, unauthorized or personal information.

## 11. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Explains purpose and vocabulary | 5 |
| Uses correct input and labelled diagram | 5 |
| Guided workflow and check | 5 |
| Independent changed-data exercise | 5 |
| Error handling, permissions and privacy | 5 |
| Reproducible evidence and presentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no unsafe conduct. Classroom pilots, named-software tests and permissions should be assessed separately before publishing a validated course.

## 12. Accessibility, offline fallback and facilitator guidance

Use descriptive links, keyboard-friendly commands, readable large-print tables and explicit text descriptions of diagrams. For Android-only or low-bandwidth learners, provide a printed worksheet with exact practice inputs and the model-check table. Teach one short step at a time and include a demonstrated recovery from a mistake. A simulated exercise can teach the principle, but is not equivalent to hands-on competency with the named product.

## 13. References

**Primary product documentation:** https://hardhat.org/docs/getting-started  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).

**Verification boundary:** This lesson is complete as written instructional content. No real novice participant, external software/account operation, production database, client interview or deployed platform is claimed to have been tested.

# CSC-T04: Python timeit: Compare Linear Search Across Input Sizes

**Module ID:** CSC-T04  
**Track:** Computer Science · practical software lesson  
**Audience:** Beginners who completed prerequisites; no unexplained tool navigation assumed  
**Prerequisites:** [CSC04](CSC04.md), [MAT01](MAT01.md), [SDE-T02](SDE-T02.md)  
**Practical outcome:** Produce and verify a specific training artifact using Python standard-library timeit (offline), or clearly mark unavailable software as NOT RUN.  
**Estimated lesson time:** 4–6 hours including demonstration, guided work and independent task  
**Primary tool:** Python standard-library timeit (offline)  
**Cost / access:** Free/local/paper alternative where possible; check current plan, supported OS and login eligibility before real use.  
**Written status:** Authored tutorial; named tool and novice classroom validation **NOT RUN**.  
**Safety:** Avoid timing shared production workloads; timeit may run code repeatedly, so use pure side-effect-free functions only.

## 1. First, understand the problem

Find last element in lists of 100 and 1,000 synthetic integers. Compare number of checks before inferring anything from noisy timings.

**Show the finished example:** Worst-case checked positions are 100 and 1000 for last-element search; 1000/100=10. Actual runtime seconds vary and were not measured during authoring.

Learners should be able to point at the expected result before opening a program. A plausible picture, automatic success message or fluent explanation is not proof of a correct or safe outcome.

## 2. Learning goals

After the lesson, the learner can:

1. Explain what the named software is for using ordinary words.
2. Identify the practice input, requested result and permissions.
3. Follow the guided steps in the intended order.
4. Check the output against an independent hand calculation, input sheet or test table.
5. Reproduce the skill with a different example and document two ways it could fail.

**If stuck:** Review [CSC04](CSC04.md), [MAT01](MAT01.md), [SDE-T02](SDE-T02.md) before repeating the guided task.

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

- Use a personal or instructor-owned folder named `practice-csc-t04`.
- Review the official source and actual installed version of **Python standard-library timeit (offline)**. Do not guess a menu, license, price or supported platform.
- Use the described fake people, requests, prices and filenames only. Do not leak identity documents, client records, employer data, tokens or authentication credentials.
- If the program is unavailable on a learner's device, do the diagram/arithmetic/worksheet route and record **NOT RUN** for the software. Concept learning and practical certification are separate.
- Follow the topic safeguard: Avoid timing shared production workloads; timeit may run code repeatedly, so use pure side-effect-free functions only.

## 6. Guided practical: watch, follow, then repeat

**Target result:** Worst-case checked positions are 100 and 1000 for last-element search; 1000/100=10. Actual runtime seconds vary and were not measured during authoring.

### Step 1: Prepare the goal

Define list size n and worst-case search target at last item; count expected linear comparisons: 100 vs 1000.

**Expected checkpoint:** Write down exactly what fictional outcome should be produced.

### Step 2: Check the practice data

Write linear-search function that iterates from start to end, returns index if found or None otherwise.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 3: Locate tool or menu

Make lists(range(100)) and list(range(1000)); verify last targets 99 and 999 are at the final indices.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 4: Create first result

Count comparisons by hand and explain why a tenfold input may require roughly tenfold worst-case checks.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 5: Continue the calculation

Read official Python timeit documentation and identify setup, repeat and number; measure only owned local computations.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 6: Check the intermediate state

Run e.g. timeit.timeit(lambda: linear_find(list_100, 99), number=1000) if supported; record actual timings, not an invented speed number.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 7: Try an error case

Repeat five times and report minimum, median and system context if actually executed. Avoid claiming one precise duration is universal.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 8: Validate the output

Compare constant overhead, CPU variation, cache effects and background tasks; do not assume observed ratio must be exactly ten.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 9: Save or inspect evidence

Build a separate binary search only on a sorted list if learner has learned it, then contrast its assumptions with linear search.

**Expected checkpoint:** Compare the screen/data with the earlier prediction before proceeding.

### Step 10: Prepare handover

Create a small chart with n on x-axis and median time on y-axis only if measured; otherwise graph counts of checks rather than guessed seconds.

**Expected checkpoint:** Explain what changed and why this action is necessary.

### Step 11: Repeat safely

Write conclusion linking O(n) to comparison-count growth and explaining why timeit results alone cannot prove asymptotic complexity.

**Expected checkpoint:** Record whether this happened: PASS, FAIL, NOT RUN or SIMULATED.

### Supporting code exercise

~~~python
from timeit import timeit

def linear_find(values, target):
    for i, v in enumerate(values):
        if v == target:
            return i
    return None

for n in (100, 1000):
    data = list(range(n))
    seconds = timeit(lambda: linear_find(data, n - 1), number=1000)
    print(n, seconds)
~~~

This sample is provided as source to inspect and run only on an authorized practice computer. No claim is made that an installed framework, editor, wallet or external service was executed by writing it.


## 7. Guided variation and model explanation

In pairs, change *one* numerical input, object name or procedure step and predict the new result **before** pressing Run or Save. The partner should compare your expected result with the original task. Repeat once with a deliberately invalid input and explain the safe response.

**Model solution for the main example:** Worst-case checked positions are 100 and 1000 for last-element search; 1000/100=10. Actual runtime seconds vary and were not measured during authoring.

### Evidence table

| Check | Expected | Observed or simulated | State |
| --- | --- | --- | --- |
| Account/device authorization | Approved practice scope | Learner fills in | PASS / NOT RUN |
| Input/data accuracy | Matches example and allowed types | Learner fills in | PASS / FAIL |
| Output correctness | Agrees with model answer | Learner fills in | PASS / FAIL / SIMULATED |
| Recovery | Safe and reversible | Learner fills in | PASS / FAIL / NOT RUN |
| Independent task | Changed data completed without hints | Assessor fills in | PASS / FAIL / NOT RUN |

## 8. Independent task: prove transfer

**Your challenge:** Compare last-element searches in lists of sizes 50, 200 and 800. Provide comparison counts, ratios and safe benchmarking plan.

**Expected answer/checking guide:** Comparison counts 50,200,800; ratios relative to 50 are 1,4,16. Report times only after execution and distinguish empirical timing from complexity.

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

**Additional safety reminder:** Avoid timing shared production workloads; timeit may run code repeatedly, so use pure side-effect-free functions only.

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

**Primary product documentation:** https://docs.python.org/3/library/timeit.html  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO checklist](../TODO.md).

**Verification boundary:** This lesson is complete as written instructional content. No real novice participant, external software/account operation, production database, client interview or deployed platform is claimed to have been tested.

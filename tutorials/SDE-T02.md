# SDE-T02: Terminal: Navigate Safely and Run a Python Project

**Module ID:** SDE-T02  
**Track / level:** Software Engineering · Level 4 practical tool lab  
**Prerequisites:** [SDE02](SDE02.md), [I01](I01.md)  
**Practical outcome:** Navigate to a practice folder, create a file and run a harmless Python script without destructive commands.  
**Estimated time:** 3–4 hours  
**Primary tool:** Windows Command Prompt or POSIX terminal  
**Cost / account / platform:** Built-in on many desktop operating systems; paper path map for phone-only students  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

A terminal is a text-based control interface. Commands run in a current directory, so always confirm location before changing files.

**See the end product first:** Navigate to a practice folder, create a file and run a harmless Python script without destructive commands. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE02](SDE02.md), [I01](I01.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Confirm location"]
  B["Create folder"]
  C["Write sample file"]
  D["Run script"]
  E["Inspect output"]
  F["Document safe recovery"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Confirm location; 2. Create folder; 3. Write sample file; 4. Run script; 5. Inspect output; 6. Document safe recovery. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Working directory | Current folder for relative commands | project/ |
| Path | File or directory address | project/main.py |
| Argument | Additional input to a command | python --version |
| Exit code | Process success/failure signal | 0 often means success |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Windows Command Prompt or POSIX terminal. Built-in on many desktop operating systems; paper path map for phone-only students. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Navigate to a practice folder, create a file and run a harmless Python script without destructive commands.

1. Open Command Prompt (Windows) or terminal (Linux/macOS). Confirm you are in your own home folder using cd (Windows) or pwd (POSIX); do not work in protected system folders.

2. Use mkdir tutorial-terminal to create a new safe folder; run cd tutorial-terminal. If it already exists, inspect first.

3. Use a simple text editor (Notepad or nano) to create hello.py containing print('Practice only'). Save it as plain UTF-8 text.

4. Use python --version or py --version on Windows, python3 --version on many POSIX systems. Record which actual interpreter works.

5. Run py hello.py / python hello.py on Windows or python3 hello.py on POSIX. Expected line: Practice only.

6. List the directory using dir (Windows) or ls (POSIX). Confirm hello.py exists and has correct extension.

7. Add a second line: print(2 + 3); rerun and expect two lines, Practice only then 5.

8. Practice using cd .. to move to parent and cd tutorial-terminal to return. Explain why absolute paths reduce confusion.

9. Provoke only a safe error by running a nonexistent script, e.g. python missing.py, then report File not found and the corrected path.

10. Create a short COMMANDS.md log listing OS, terminal type, commands tried, outputs actually observed and errors. Do not use delete, format, chmod 777 or shell download execution commands.



## 7. Worked result and checks

hello.py should print Practice only and then 5 after the second line is added. A missing.py call should fail without changing files.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Create separate folder pricecheck, write print(3*40+300), run and record ₦420 conceptually (Python prints numeric 420), then move out and back using safe cd commands.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

The calculation outputs integer 420; evidence includes current path, file listing and an observed command result.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Launching terminal in wrong folder; filename hello.py.txt; wrong Python alias; copying commands designed for another OS; destructive command not understood.

**Recovery method:** (a) stop at the step that differs, (b) preserve the original, (c) check prerequisites and data types, (d) retry with a small safe input, (e) record what changed, and (f) obtain approved help where access/privacy are involved.

## 11. Knowledge check and answers

1. **Why begin with a clear outcome?** It lets you detect whether the exercise actually worked.
2. **Why separate sample evidence from real evidence?** Fictional data cannot support claims about people or an actual deployed system.
3. **How should an unperformed software action be recorded?** As **NOT RUN**, not PASS.
4. **What makes a claim reproducible?** Inputs, assumptions, steps, environment and expected checks are available.
5. **What must a good conclusion contain?** The specific result, correct scope, at least one limitation and an appropriately cautious claim.

## 12. Mastery rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains terms and states a measurable target | 5 |
| Follows a logical, labelled process with diagram | 5 |
| Completes guided calculations/actions correctly | 5 |
| Solves changed-data independent task | 5 |
| Checks errors, limitations, data ethics and authorization | 5 |
| Preserves reproducible evidence and communicates clearly | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with no serious privacy/authorization breach. **Theory-only completion** does not certify operation of named software. An assessor should review actual artifacts; no classroom pilot is claimed here.

## 13. Offline, accessibility and facilitator notes

Offer a readable printed version, keyboard navigation or assisted input as needed, text descriptions instead of colour-only diagrams and short 10–20 minute practice segments. Use simple terms, repeat the smallest task, then attempt the independent variation. Do not exclude learners because they lack a paid licence, fast internet or modern laptop. Facilitators must review tool-version-specific instructions and record actual learner stumbling points.

**Safety boundary:** Never run commands pasted from strangers without understanding. No elevated permissions or destructive operations are needed.

## 14. References and next step

- **Next in this writing batch:** [SDE-T03](SDE-T03.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/using/cmdline.html

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.

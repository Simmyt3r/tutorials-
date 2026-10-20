# SDE-T03: Python venv and pip: Isolated Reproducible Dependencies

**Module ID:** SDE-T03  
**Track / level:** Software Engineering · Level 4 practical tool lab  
**Prerequisites:** [SDE03](SDE03.md), [SDE-T02](SDE-T02.md)  
**Practical outcome:** Create, activate, inspect and reproduce an isolated project environment safely.  
**Estimated time:** 3–5 hours  
**Primary tool:** Python venv and pip  
**Cost / account / platform:** Free Python installation; internet only when deliberately installing packages  
**Content status:** Authored Markdown, NOT independently learner-validated or tool-version verified.  
**Last software test:** Not yet tested for this lesson; report local versions and observed outcomes separately.  

## 1. Start with a familiar problem

Different projects may need different dependencies. A virtual environment limits package conflicts but does not sandbox malicious code or replace system security.

**See the end product first:** Create, activate, inspect and reproduce an isolated project environment safely. The finished work must include an evidence table that distinguishes actually performed steps from planned or simulated ones.

## 2. Learning outcomes

By the end, you should be able to (1) explain the process in everyday language, (2) perform the guided sequence on **fictional** data, (3) check the expected result and spot one misleading conclusion or failure, and (4) independently transfer the skill to another scenario.

**Prerequisite check:** If a term is unfamiliar, revisit [SDE03](SDE03.md), [SDE-T02](SDE-T02.md). An ID names an authored lesson, not a claim that every learner has mastered it.

## 3. Diagram and plain-text explanation

~~~mermaid
flowchart LR
  A["Check interpreter"]
  B["Create venv"]
  C["Activate or use direct executable"]
  D["Inspect pip"]
  E["Record requirements"]
  F["Deactivate and recover"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text alternative:** 1. Check interpreter; 2. Create venv; 3. Activate or use direct executable; 4. Inspect pip; 5. Record requirements; 6. Deactivate and recover. Draw six boxes with arrows in this order on paper if your Markdown reader does not support Mermaid.

## 4. Vocabulary in plain English

| Term | Meaning | Example |
| --- | --- | --- |
| Virtual environment | Project-scoped Python interpreter/packages | .venv |
| pip | Python package installer | python -m pip |
| Pin | Fixed dependency version | package==x.y.z |
| requirements.txt | Declared dependencies | Reinstall recorded versions |

**Two-minute recall:** Explain the difference between the first two terms without looking at the table, then give your own example.

## 5. Prepare the exercise safely

Required: Python venv and pip. Free Python installation; internet only when deliberately installing packages. Make a folder or paper booklet labelled **PRACTICE - SYNTHETIC DATA**; keep original input separate from edited work. Do not use client, student, patient, staff or account data.

When a tool or account is unavailable, first complete the table-and-diagram alternative; mark actual software execution **NOT RUN**. When a command or provider UI differs by version, record the observed version and error instead of inventing a successful screen.

## 6. Guided practical: I do, we do, you do

**Target artifact:** Create, activate, inspect and reproduce an isolated project environment safely.

1. Create empty practice folder and inspect actual Python version using python --version (or python3 / py). Use only your own directory.

2. Run python -m venv .venv (substitute the Python invocation confirmed on your machine). Do not commit .venv.

3. Windows Command Prompt: .venv\Scripts\activate.bat; POSIX shell: source .venv/bin/activate. If policies prevent activation, run the environment's Python executable directly instead of disabling security controls.

4. Check python -m pip --version and observe that its location points inside your practice .venv. If interpreter mismatch occurs, do not install globally.

5. Inspect already available packages with python -m pip list. Empty/short listing is valid; no package installation is required for core lab.

6. To practice dependency locking safely, create requirements.txt with a **non-executed sample** such as pytest==<verified version> only after checking a trustworthy version/source; placeholders are documentation, not installable requirements.

7. If an instructor supplies a verified package and network access, install it with python -m pip install -r requirements.txt; otherwise label installation NOT RUN and keep an empty valid requirements.txt.

8. Use python -m pip freeze to record actual installed package versions. Distinguish a generated environment-specific freeze from a carefully reviewed production lockfile.

9. Deactivate using deactivate where supported, then demonstrate that .venv Python remains runnable via its explicit path.

10. Document rebuild: remove only the known disposable .venv folder when authorized, recreate and reinstall from verified requirements. Never delete unknown directories as a classroom exercise.



## 7. Worked result and checks

Expected on successful creation: .venv directory and an environment-specific Python/pip. The lesson does not claim to have installed any external package.

**Checkpoint:** Compare the produced artifact against this result. Mark the checkpoint **PASS** only if you observed it in the relevant environment, **FAIL** if observed outcome differs, or **NOT RUN / SIMULATED** when you only traced the steps. Correct errors before moving on.

## 8. Independent assignment: a different example

Set up a second toy project called library-env; record the Python path, show why project A/B package lists could differ, and provide reproducibility steps without global installs.

**Submit:** Your own source document/code or explicitly labelled paper simulation; labelled diagram; completed sample input/output table; at least four test cases or verification checks; error/recovery note; and an evidence record (command/action, expected, observed or NOT RUN, date, tool version if used).

## 9. Model answer or checking guide

Reproduction notes must name the environment creation command, Python version observed, requirements manifest and PASS/NOT RUN outcome.

**Extension:** Teach this topic to a classmate using a new non-sensitive example. Ask them to identify one edge case and one limitation. Record the feedback rather than changing the evidence retrospectively.

## 10. When things go wrong

Common traps: Calling system pip; committing .venv; installing unknown packages; copying an unverified version pin; disabling execution-policy protections unnecessarily.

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

**Safety boundary:** A venv is not a malware sandbox. Install only vetted dependencies from official sources in an approved environment.

## 14. References and next step

- **Next in this writing batch:** [SDE-T04](SDE-T04.md)
- **Curriculum map:** [Tutorial Graph](../tutorial%20graph.md)
- **Repository checklist:** [TODO](../TODO.md)
- **Official resource for independent verification:** https://docs.python.org/3/library/venv.html

**Publication note:** This authored lesson is supplied for internal teaching review; it is not evidence that external tools, APIs, users or real-world research have been tested.

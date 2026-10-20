# DEV-T02: Docker: Build a Small Offline Calculation Container and Test Isolation

**Module ID:** DEV-T02  
**Track / level:** DevOps and Software Reliability · Specialist hands-on software practical  
**Audience:** Learners with beginner ICT, files, tables and relevant prerequisites  
**Prerequisites:** [DEV03](DEV03.md), [DEV-T01](DEV-T01.md), [SDE-T02](SDE-T02.md)  
**Outcome:** Produce a correct small practice data or tool artifact, verify it independently and recover from a changed-input failure.  
**Estimated duration:** 4–6 hours of guided demonstration, follow-along and independent practical  
**One primary tool:** Docker Engine/Desktop on supported authorized computer  
**Required access/cost:** Approved device/account where available; paper or fully offline simulated equivalent allowed for conceptual learning.  
**Authored status:** Written tutorial ready for review; independent novice validation and named-tool execution are NOT RUN by the author.  
**Version policy:** Record actual version/date during a real software trial, not invented release numbers.

## 1. Begin with the finished example

A self-contained Python script prints 'Practice total: 120' from 3 copies at ₦40. It needs no network, ports, volumes, accounts or production services.

**Expected final output:** Initial app result 3×₦40=₦120. After copies=4 and a new build, output ₦160; without rebuilding, old image still contains earlier app.py.

In data engineering, the right-looking chart or a green indicator can conceal bad data. A credible learner checks the exact input, the formula or query, the output and every relevant permission.

## 2. Learning objectives

After completing this practical, you should be able to:
1. Explain the tool's job, the source file and the expected result in your own words.
2. Prepare a permitted, fictional practice dataset or test input.
3. Perform the guided workflow or distinguish a paper simulation from real execution.
4. Use a hand calculation or independent check to verify the result.
5. Correct an invalid case without destroying original input or exposing private information.
6. Complete a changed-data assignment independently.

**Prerequisite recovery:** [DEV03](DEV03.md), [DEV-T01](DEV-T01.md), [SDE-T02](SDE-T02.md). Do not skip into database administration or CI execution if file editing, formulas and permission checks are unfamiliar.

## 3. Visual process and an equivalent text route

~~~mermaid
flowchart LR
  A["Prepare owned synthetic source"]
  B["Open correct tool and version"]
  C["Enter or import input"]
  D["Transform or run checks"]
  E["Compare exact expected output"]
  F["Save evidence and safe handover"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text version:** 1. Prepare owned synthetic source; 2. Open correct tool and version; 3. Enter or import input; 4. Transform or run checks; 5. Compare exact expected output; 6. Save evidence and safe handover. The output must still be assessable when Mermaid, images or internet access are unavailable.

## 4. New vocabulary for beginners

| Word | Meaning | Example |
| --- | --- | --- |
| Input | Source values entered into tool | Invented CSV row |
| Schema | Column names and data types | qty integer |
| Transformation | Calculation or change to a dataset | qty × price |
| Validation | Check rules and errors | Reject negative quantity |
| Evidence | What was actually observed | File, log or NOT RUN |
| Rollback | Restore previous safe state | Copy/revert without deleting source |
| Access scope | Who can operate or see data | Own practice account |

**Micro-check:** Explain the difference between an invented worked answer, an actually observed application result and a tested real-world conclusion.

## 5. Set up a safe practice area

Create a folder `practice-dev-t02` on an owned or instructor-approved device. Make a copy of input before changing it. Never use live student grades, payroll, patient records, payment credentials or a production database or repository. For paid, web-only, server or hardware-dependent tools, verify actual eligibility and provide the paper alternative without pretending the tool was operated.

**Specific safeguard:** Containers share host kernel and do not make arbitrary code safe. Never mount secrets, publish ports or delete unrelated containers/images in a class.

## 6. Guided practical: do one step and check

### Step 1: Define output

Check device can run approved Docker Engine/Desktop with supported OS/virtualization; low-resource learners can trace Dockerfile on paper.

**What to check:** Every learner can state the expected result without opening software.

### Step 2: Prepare fictional input

Make new owned folder toy-container with app.py, Dockerfile, .dockerignore and README.md; keep .env and credentials out entirely.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 3: Inspect tool and permissions

Write app.py containing copies=3; price=40; assert copies*price==120; print('Practice total: 120').

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 4: Create sample

Write Dockerfile FROM an official supported python slim image with explicit tag, WORKDIR /app, COPY app.py . and CMD python app.py.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 5: Run initial operation

Create .dockerignore excluding .git, .env, __pycache__, local exports and data files. Explain how build context otherwise includes unintended files.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 6: Check intermediate values

If Docker is available, run docker build -t practice-quote:local . in this owned folder. Inspect actual build errors/size rather than invent success.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 7: Try invalid input

Run docker run --rm --network none --read-only practice-quote:local. No ports or host volumes; verify observed output equals Practice total: 120.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 8: Compare with source

Change copies to 4 in source and explain why old image still prints 120 until rebuilt; rebuild and expect 160.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 9: Save safe result

Run docker image ls to identify local image and explain base image provenance, digest pinning for reproducibility and patch responsibility.

**What to check:** Pause to compare with the model arithmetic and note any differences.

### Step 10: Recover or inspect

Explain difference between a container and VM and why `--network none`/`--read-only` reduce exposure but do not provide complete sandbox security.

**What to check:** Explain exactly what changed, and why the next action is appropriate.

### Step 11: Record proof

Record hardware, Docker version, image tag, observed output or NOT RUN, plus safe cleanup steps using exact known practice image only.

**What to check:** Save genuinely observed output or mark named-tool action NOT RUN.

### Example training file or commands

~~~text
# Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]

# app.py (put in a separate file)
copies = 3
price = 40
assert copies * price == 120
print('Practice total: 120')
~~~

When the block shows content for different filenames, put each section into the appropriate named file. Run only on owned isolated resources. The code/SQL/YAML block is instructional source, not a claim that the tool was executed.


## 7. Worked answer and verification table

**Correct illustrative outcome:** Initial app result 3×₦40=₦120. After copies=4 and a new build, output ₦160; without rebuilding, old image still contains earlier app.py.

| Evidence item | Expected | Actual / status |
| --- | --- | --- |
| Source rights | Invented, permission-cleared sample | PASS / FAIL / NOT RUN |
| Data shape | Correct columns/types and count | PASS / FAIL / SIMULATED |
| Calculations / queries | Same as hand-checked result | PASS / FAIL / NOT RUN |
| Invalid case | Rejected or safely explained | PASS / FAIL / NOT RUN |
| Tool run | Output observed in named software | PASS / FAIL / NOT RUN |
| Handover | Reopenable source and limitations | PASS / FAIL / SIMULATED |

An illustration may present a worked result, but real acceptance requires the actual environment and output. Never create a fictitious screenshot or success log.

## 8. Independent learner exercise

**Task:** Design separate owned container for qty=5 unit=₦30, using no network and read-only root FS. Predict output and name one risk from copying entire workspace.

**Model answer and grading guide:** 5×30=₦150. Unrestricted `COPY . .` can inadvertently embed secrets or personal files; .dockerignore mitigates but source review still required.

Submit your source or paper worksheet, actual query/formula/workflow, safe folder or repository path (no identifying information), changed-data answer, error case, diagram text alternative, evidence states and short reflection.

**Challenge extension:** Change a single numeric input so that a previously correct result becomes different. Predict the direction of change first; perform a separate verification rather than copying the teacher's figures.

## 9. Common failure and recovery

| Symptom | Possible reason | Safe correction |
| --- | --- | --- |
| Incorrect totals | Text treated as numbers, duplicated rows, bad formula | Review source types and recompute by hand |
| Tool cannot start | Unsupported system, permissions, quota | Use documented alternative; mark NOT RUN |
| Query/update failed | Type/constraint or transaction state | Preserve source, inspect error and roll back practice change |
| Data or access changed unexpectedly | Wrong permissions, branch or database | Stop, verify owner/scope, restore approved sample |
| Export lost important content | File format doesn't preserve formulas/links | Retain editable original and recheck export |
| Result looks impressive but is unverified | Missing comparison source | Mark hypothetical/UNVERIFIED; retest before claims |

**Additional cautions:** Containers share host kernel and do not make arbitrary code safe. Never mount secrets, publish ports or delete unrelated containers/images in a class.

## 10. Five practice questions with answers

1. **What is the main success check?** It matches the explicitly calculated or specified result using approved inputs.
2. **Why label synthetic figures?** To avoid fabricating sales, research or engineering evidence.
3. **What if an external platform is not available?** Complete an accessible conceptual route and record NOT RUN for the product operation.
4. **Why preserve the raw data?** It permits correction, recovery and independent audit.
5. **Can you safely run an unfamiliar query against a real database?** No; use owned local sandbox and explicit authorization.

## 11. Assessment rubric (30 marks)

| Criterion | Points |
| --- | ---: |
| Understands tool, data and terminology | 5 |
| Correct setup, diagram and safe input | 5 |
| Guided procedure accurate | 5 |
| Independent changed-data calculation | 5 |
| Troubleshooting, ethics and rollback | 5 |
| Verifiable evidence and clear writing | 5 |
| **Total** | **30** |

**Mastery standard:** 24/30 without a critical privacy or permission violation. Actual named-software proficiency must be assessed on a functioning authorized environment.

## 12. Accessibility, low connectivity and instructor checks

Provide text descriptions of charts, numbered commands, large readable data tables and a paper dataset with every expected figure. Students with Android-only access can hand-check the arithmetic or design the SQL/workflow in writing, but should not be certified as having run Power BI, Docker or database software. A real beginner pilot and actual version-specific execution test remain prerequisites to a validated teaching release.

## 13. Official documentation and course progression

**Official reference:** https://docs.docker.com/get-started/  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).

**Review status:** Authored lesson only. No real financial reporting, production database migration, external Google/Microsoft service activity, CI run, ETL orchestration or Docker build is asserted as executed here.

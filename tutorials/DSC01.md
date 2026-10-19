# DSC01: Python Notebooks and Reproducible Environments

**Module ID:** DSC01  
**Track / level:** DSC · Data Science · L4 specialization  
**Prerequisites:** [E03](E03.md), [F07](F07.md), [I01](I01.md); review Python basics before starting  
**Outcome:** Create a local Python environment, start JupyterLab, rerun notebook cells in order, and document how to reproduce results.  
**Estimated time:** 2–4 hours including practical work  
**Access:** Free/open-source tools when locally installed; computer recommended; no cloud account necessary for the primary route.  
**Safety and ethics:** Synthetic or clearly licensed reusable data only; no actual learner/patient personal records.  
**Status:** Authored Markdown tutorial; technical and novice practical review pending  
**Last tested:** Full lesson not yet independently run with learners; software-version-dependent steps require local verification.

## 1. What you will be able to do

Create a local Python environment, start JupyterLab, rerun notebook cells in order, and document how to reproduce results.

## 2. Workflow map

~~~mermaid
flowchart LR
    Folder[Project folder] --> Venv[Isolated Python environment]
    Venv --> Notebook[Notebook with annotated cells]
    Notebook --> Clean[Restart kernel and Run All]
    Clean --> Evidence[Verified output and dependency record]
~~~

**Text alternative:** flowchart LR
    Folder[Project folder]  leads to  Venv[Isolated Python environment]
    Venv  leads to  Notebook[Notebook with annotated cells]
    Notebook  leads to  Clean[Restart kernel and Run All]
    Clean  leads to  Evidence[Verified output and dependency record].

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| Notebook | A document mixing editable code, notes and outputs | .ipynb |
| Cell | One executable or text section | Python code cell |
| Kernel | Process running the code | selected Python environment |
| Virtual environment | Project-isolated package installation | .venv |
| Reproducibility | Ability to repeat an analysis from recorded inputs/steps | restart and run all |

## 4. Starting safely

Python 3 and the `venv` module must be installed; JupyterLab is free/open source but installation downloads packages. A laptop is recommended. A phone-only learner can follow the printable cell-tracing alternative; do not imply an offline notebook executed if it has not.

For Windows PowerShell:

~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install jupyterlab pandas matplotlib
.\.venv\Scripts\python.exe -m jupyter lab
~~~

For Linux/macOS terminals:

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install jupyterlab pandas matplotlib
.venv/bin/python -m jupyter lab
~~~

Create the environment in a fresh project folder. Open the local Jupyter URL printed by the command, create a Python notebook, and select the kernel associated with the environment. Never publish a notebook server or share its access token casually. If the system has no Python package installation support, use a supervised machine or the paper activity.

## 5. Guided first notebook

Create a **Markdown cell** titled "Practice attendance summary: synthetic data only", then a code cell:

~~~python
attendance = [4, 5, 3, 6]
total = sum(attendance)
average = total / len(attendance)
print("Total:", total)
print("Average:", average)
~~~

**Expected output:** `Total: 18` and `Average: 4.5`.

Create another code cell:

~~~python
print("Sessions:", len(attendance))
print("Highest:", max(attendance))
~~~

**Expected:** 4 sessions, highest 6. From the menu, use **Restart Kernel and Run All Cells** (name may vary by version). Results must match without depending on manually created variables from old runs.

## 6. Document the environment and data

Run `python -m pip freeze` using the **environment's Python**, save the output to a private dependency snapshot, and note the Python version (`python --version`). The output records your actual installed versions; it is not a security guarantee or always a fully portable lockfile. Keep `.venv/` out of Git. Label data as synthetic and record any random seed used in future exercises.

## 7. Independent practice

Use `[2, 8, 4, 6]`. Make a notebook containing a heading, computation of total/mean/range, and a plain-language paragraph. Restart and run every cell.

## 8. Worked answer

Total `20`, mean `5.0`, minimum `2`, maximum `8`, range `6`. A good notebook identifies the input as invented, runs from a clean kernel, and lists the environment information needed to repeat it.

## 9. Common problems

| Problem | Recovery |
| --- | --- |
| `jupyter` not recognized | Launch using the environment-specific `python -m jupyter lab` |
| Variable works only after running cell 7 | Restart and run in order; fix hidden state |
| Wrong Python kernel | Select the correct environment/kernel and restart |
| Installation fails offline | Use paper tracing; record the lab as not executed |
| Notebook publishes sensitive information | Remove sensitive outputs, revoke access and follow policy |

## 10. Mini-project

Build a notebook that computes a weekly study-plan summary from invented hours, adds explanatory text and a limitations paragraph. Do not present estimates as observations.

## 11. Self-check and answers

1. **Why use venv?** To isolate package installations.
2. **What is a kernel?** The process executing cells.
3. **Why restart and run all?** To catch hidden state/order dependence.
4. **Does pip freeze prove full repeatability?** No; it records versions but not every external dependency or dataset.
5. **What must accompany a notebook?** Data provenance, environment, execution steps and expected outputs.

## 12. Offline route

Print the four cells, annotate variable state after each and solve the independent numbers with a calculator or paper.

## 14. Assessment: independent mastery

For each ordinary DSC01–DSC05 lesson, award 5 points each for (a) vocabulary and conceptual accuracy, (b) guided or honest simulated task, (c) independent different-data task, (d) checkable computations/evidence, (e) limitations and troubleshooting, and (f) privacy/accessibility/clear reporting. **Total = 30; suggested mastery = 24/30**, subject to critical ethics and evidence conditions. For **DSC-C**, use its dedicated 100-point rubric in Section 9 instead.

## 15. Recommended next step and further reading

**Prerequisites:** [E03](E03.md), [F07](F07.md), [I01](I01.md); review Python basics before starting  
**Next:** [DSC02](DSC02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [Project Jupyter installation](https://jupyter.org/install), [Python venv guide](https://docs.python.org/3/tutorial/venv.html), [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html), [Matplotlib documentation](https://matplotlib.org/stable/users/index.html).

**Author verification note:** Written exercises and expected results provided; independently observed novice success, accessibility review and environment-specific execution evidence have not yet been recorded.

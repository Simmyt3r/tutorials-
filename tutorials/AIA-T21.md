# AIA-T21: Gradio: Wrap a Validated Practice Function in a Local Interface

**Module ID:** AIA-T21  
**Specialization:** Applied AI · named-tool practical  
**Prerequisites:** [AIA-T11](AIA-T11.md), [SDE02](SDE02.md)  
**Observable objective:** Safely demonstrate a small task in Gradio Python package and a local browser and independently verify its output.  
**Duration:** 4–6 hours including independent variation  
**Platform:** Gradio Python package and a local browser; see current official documentation for supported versions and licence.  
**Offline and budget route:** Paper or local Python scripts where applicable; do not claim named framework use if only paper is completed.  
**Authorship status:** Fully written Markdown lesson; **actual named software and novice review NOT RUN** during writing.

## 1. Begin with a familiar example

Text box accepts a positive integer quantity and returns an explanatory practice quote at ₦40 per copy without contacting a payment service.

**Expected end product:** Expected input '3' returns 'Practice total: ₦120'; 'three', zero or greater than 100 should return a polite validation error. No quote or payment is actually sent.

A system that returns an answer is not automatically a reliable or authorized system. Our learner must know where inputs come from, how to test them and who approves any meaningful action.

## 2. Learning outcomes

You should be able to:
1. Identify exactly one tool, its purpose, prerequisites and supported environment.
2. Build a controlled practice input with a known expected result.
3. Follow small steps, retaining errors instead of hiding them.
4. Explain a simple diagram and independent validation check.
5. Rework the same task on changed fictional input and document limitations.

**Prerequisite refresh:** [AIA-T11](AIA-T11.md), [SDE02](SDE02.md).

## 3. Process and diagram

~~~mermaid
flowchart LR
  A["State fictional requirement"]
  B["Check permission and version"]
  C["Prepare bounded input"]
  D["Run/trace the tool"]
  E["Verify labels or calculations"]
  F["Review risks and evidence"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Diagram text equivalent:** 1. State fictional requirement; 2. Check permission and version; 3. Prepare bounded input; 4. Run/trace the tool; 5. Verify labels or calculations; 6. Review risks and evidence. The control route should be readable in print even when Mermaid is not rendered.

## 4. New words in plain English

| Term | Explanation | In this lab |
| --- | --- | --- |
| Dataset | Collection of practice records | Small fictional sentences/requests |
| Label | Expected correct category or result | REQUEST vs FEEDBACK |
| Baseline | Simple method to compare against | Paper lookup or calculator |
| Version | Specific software release | Actual installed package, if used |
| Validation | Checking rules on inputs and results | Reject bad type or unsupported claim |
| Trace | Steps of processing retained in order | Input → node → checked output |
| Evidence | Factually observed behaviour | PASS/FAIL/NOT RUN, not a guessed screenshot |

## 5. Prepare the tool and expected evidence

Use **Gradio Python package and a local browser** only in an owned/approved environment. Before installation, check actual OS/CPU/RAM, library compatibility, licences and any downloaded model weights. Create `practice-aia-t21` with dummy inputs and write what you expect **before** you execute anything.

If the software cannot be installed, do the same calculations and tracing on paper but clearly distinguish **conceptual competence** from **named tool proficiency**. Do not use student work, identifiable files, API keys or confidential data in a hosted experiment.

## 6. Guided task: follow and check each action

### Step 1. Define

Write a pure Python validator quote(text) that strips input, rejects non-digits and disallows 0 or values above 100.

**Checkpoint:** Label every practice record synthetic.

### Step 2. Prepare

Test calculator by hand: 3 practice copies at ₦40 each = ₦120; string 'three' must return a clear input error.

**Checkpoint:** Note the expected state before moving on.

### Step 3. Check

Create isolated Python venv and install Gradio using current official instructions, recording actual package version if run.

**Checkpoint:** State how this operation can be checked independently.

### Step 4. Configure

Open local script and create gr.Interface(fn=quote, inputs='text', outputs='text') with a purpose and disclaimer.

**Checkpoint:** Note the expected state before moving on.

### Step 5. Run

Launch bound to 127.0.0.1 on authorized machine, without public-share mode or exposing a server to network.

**Checkpoint:** State how this operation can be checked independently.

### Step 6. Verify

In browser enter '3', check result '₦120'; enter 'three' and check error path; compare actual output to agreed expectation.

**Checkpoint:** Note the expected state before moving on.

### Step 7. Inspect

Try '0', '101' and blank string to confirm bounded input and explain failure causes.

**Checkpoint:** State how this operation can be checked independently.

### Step 8. Review

Inspect screen labels, keyboard focus and error readability; design printed route for learner without local Python.

**Checkpoint:** Note the expected state before moving on.

### Step 9. Document

Stop local server, document whether browser access and package install were observed, and list version/environment.

**Checkpoint:** State how this operation can be checked independently.

### Step 10. Repeat

Explain difference between a demo UI and authenticated, monitored, payment-ready production service.

**Checkpoint:** Save a real output if observed, or explicitly mark tool test NOT RUN.

### Optional local Python component

~~~python
import gradio as gr

def quote(text):
    if not text.isdigit():
        return 'Enter whole-number quantity (1 to 100).'
    n = int(text)
    if not 1 <= n <= 100:
        return 'Enter whole-number quantity (1 to 100).'
    return f'Practice total: ₦{n * 40}'

demo = gr.Interface(fn=quote, inputs='text', outputs='text', title='Practice print quote')
demo.launch(server_name='127.0.0.1', share=False)
~~~

Do not mistake a code example for a successful execution. When installing the named framework, confirm its current APIs against the official documentation rather than treating any illustrative snippet as universally compatible.


## 7. Worked example and answer inspection

**Worked result:** Expected input '3' returns 'Practice total: ₦120'; 'three', zero or greater than 100 should return a polite validation error. No quote or payment is actually sent.

| Test | Expected result | Evidence status |
| --- | --- | --- |
| Permissions | Owned or authorized synthetic data | PASS / FAIL / NOT RUN |
| Correct example | Reproduces the worked result | PASS / FAIL / SIMULATED |
| Bad input or unsupported request | No silent acceptance or side effect | PASS / FAIL / NOT RUN |
| Actual platform run | Software identified and output recorded | PASS / FAIL / NOT RUN |
| Ethical/privacy gate | No leaked confidential data, no unapproved actions | PASS / FAIL / NOT RUN |

**Why this matters:** A fluent answer may still be incorrect. Model scores depend on datasets and labels; a one-query or one-screen demonstration never establishes operational safety or general reliability.

## 8. Try independently

**Changed exercise:** Build the same UI for fictional ₦25-per-page photocopy service and test '4', '0', '-1', '101'. List valid results and expected errors.

Hand in (a) your input/source or invented dataset, (b) code/configuration or paper diagram, (c) expected and observed output, (d) one invalid case and expected safe response, (e) a short limitations note and (f) the honest table above.

**Model answer:** 4 pages costs ₦100; others invalid under positive whole number max 100. Actual Gradio operation needs a recorded observed browser run.

## 9. Troubleshooting and common misconceptions

- Tool will not launch: check actual platform support, available memory, package compatibility and official installation guidance.
- Output differs from worked example: check data, versions, input formats, randomness and hidden model downloads before changing the answer key.
- Missing value: use a documented missing/error state, never zero by convenience.
- A framework reports success: separately check correctness, authorization, privacy and accessibility.
- Code or documentation appears current but will not import: use exact installed API reference; note **unverified syntax** where you only designed a workflow.
- Resource, account or access barrier: complete an honest paper equivalent and schedule separate device assessment.

**Safety boundary:** Do not enable public sharing or upload untrusted files in a beginner lab. Local hosting still requires basic access and dependency review.

## 10. Knowledge check and solutions

1. **What makes a lab repeatable?** Original inputs, tools/versions, ordered steps and observed or expected results.
2. **Why have a gold answer?** So evaluation does not use the generated result as its own judge.
3. **When is an answer unknown?** When given evidence cannot support the claim.
4. **What if a button or API differs?** Consult the current tool documentation and state version-specific differences.
5. **Does writing a workflow deploy it?** No; deployed and tested require independent evidence.

## 11. Assessment and marking

| Criterion | Marks |
| --- | ---: |
| Concepts, scope and prerequisites explained | 5 |
| Safety and data/licence checks | 5 |
| Correct guided example and diagram | 5 |
| Independent changed case | 5 |
| Error handling, limitations and verification | 5 |
| Clear reproducible evidence | 5 |
| **Total** | **30** |

**Target:** 24/30 with no critical privacy or authorization breach. A written paper exercise is never marked as a verified software run.

## 12. Offline route, accessibility and teaching notes

Provide text alternatives for every diagram, large print, descriptive headings and short instructions. Offer a guided class demo on a shared approved device where tool availability is limited. Avoid large forced downloads or creating consumer accounts for under-age learners. Check results with a real novice and version-specific software trial before marking classroom validation complete.

## 13. Official reading and curricular progress

**Official reference:** https://www.gradio.app/guides/quickstart  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Review status:** Written lesson only; app-version execution, domain expertise review and actual novice test still pending.

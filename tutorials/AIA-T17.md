# AIA-T17: LangChain: Build a Bounded, Testable Tool-Using Workflow

**Module ID:** AIA-T17  
**Specialization:** Applied AI · named-tool practical  
**Prerequisites:** [AIA-T11](AIA-T11.md), [SDE02](SDE02.md)  
**Observable objective:** Safely demonstrate a small task in LangChain with a locally tested Python environment; offline function-only fallback and independently verify its output.  
**Duration:** 4–6 hours including independent variation  
**Platform:** LangChain with a locally tested Python environment; offline function-only fallback; see current official documentation for supported versions and licence.  
**Offline and budget route:** Paper or local Python scripts where applicable; do not claim named framework use if only paper is completed.  
**Authorship status:** Fully written Markdown lesson; **actual named software and novice review NOT RUN** during writing.

## 1. Begin with a familiar example

A fictional shop request '3 notebooks at ₦150' must be routed to an approved multiplication function and produce ₦450, with no payment action.

**Expected end product:** Correct output is ₦450 for three notebooks at ₦150. Negative or string quantity is invalid. A language model may choose a tool, but approval and arithmetic correctness are established separately.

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

Use **LangChain with a locally tested Python environment; offline function-only fallback** only in an owned/approved environment. Before installation, check actual OS/CPU/RAM, library compatibility, licences and any downloaded model weights. Create `practice-aia-t17` with dummy inputs and write what you expect **before** you execute anything.

If the software cannot be installed, do the same calculations and tracing on paper but clearly distinguish **conceptual competence** from **named tool proficiency**. Do not use student work, identifiable files, API keys or confidential data in a hosted experiment.

## 6. Guided task: follow and check each action

### Step 1. Define

Write test inputs quantity=3, unit_price=150; require integers and a maximum reasonable quantity before choosing an orchestration framework.

**Checkpoint:** Label every practice record synthetic.

### Step 2. Prepare

Draw question→validation→allowlisted price calculator→output review, keeping the model separate from deterministic business logic.

**Checkpoint:** Note the expected state before moving on.

### Step 3. Check

Install a supported Python environment and review the current official LangChain integration packages; don't copy legacy imports from unrelated version tutorials.

**Checkpoint:** State how this operation can be checked independently.

### Step 4. Configure

Create a pure Python function total(quantity, price) checking booleans, negative numbers and too-large inputs before returning an integer.

**Checkpoint:** Note the expected state before moving on.

### Step 5. Run

Wrap that function as a tool using current official LangChain documentation only if the installed package and approved runtime are available.

**Checkpoint:** State how this operation can be checked independently.

### Step 6. Verify

Configure a deliberately narrow allowed-tools list containing **only** that calculation; do not expose file access, shell execution, email or financial APIs.

**Checkpoint:** Note the expected state before moving on.

### Step 7. Inspect

Ask for a calculation on the invented request and compare proposed tool arguments with the original order before execution.

**Checkpoint:** State how this operation can be checked independently.

### Step 8. Review

Compute by hand 3×150=₦450 and compare output. If a model paraphrases output incorrectly, explain why deterministic truth wins.

**Checkpoint:** Note the expected state before moving on.

### Step 9. Document

Test quantity=-1, quantity='three' and an unrelated request to delete files; all must be rejected or produce a safe error.

**Checkpoint:** State how this operation can be checked independently.

### Step 10. Repeat

Log each allowed tool call, explicit user instruction, validation result, result and exception (but no secret prompts).

**Checkpoint:** Save a real output if observed, or explicitly mark tool test NOT RUN.

### Optional local Python component

~~~python
def calculate_total(quantity, unit_price):
    if type(quantity) is not int or type(unit_price) is not int:
        raise TypeError('Use whole number inputs')
    if not (1 <= quantity <= 100) or unit_price < 0:
        raise ValueError('Out of allowed range')
    return quantity * unit_price

assert calculate_total(3, 150) == 450
print(calculate_total(3, 150))
~~~

Do not mistake a code example for a successful execution. When installing the named framework, confirm its current APIs against the official documentation rather than treating any illustrative snippet as universally compatible.


## 7. Worked example and answer inspection

**Worked result:** Correct output is ₦450 for three notebooks at ₦150. Negative or string quantity is invalid. A language model may choose a tool, but approval and arithmetic correctness are established separately.

| Test | Expected result | Evidence status |
| --- | --- | --- |
| Permissions | Owned or authorized synthetic data | PASS / FAIL / NOT RUN |
| Correct example | Reproduces the worked result | PASS / FAIL / SIMULATED |
| Bad input or unsupported request | No silent acceptance or side effect | PASS / FAIL / NOT RUN |
| Actual platform run | Software identified and output recorded | PASS / FAIL / NOT RUN |
| Ethical/privacy gate | No leaked confidential data, no unapproved actions | PASS / FAIL / NOT RUN |

**Why this matters:** A fluent answer may still be incorrect. Model scores depend on datasets and labels; a one-query or one-screen demonstration never establishes operational safety or general reliability.

## 8. Try independently

**Changed exercise:** Design an allowlisted tool for 4 pens at ₦75 = ₦300; add request to delete orders and a request with quantity=0; specify accepted/denied paths.

Hand in (a) your input/source or invented dataset, (b) code/configuration or paper diagram, (c) expected and observed output, (d) one invalid case and expected safe response, (e) a short limitations note and (f) the honest table above.

**Model answer:** Valid order returns ₦300. Unrelated delete request denied, quantity=0 rejected under positive-count rule. No production transaction permitted.

## 9. Troubleshooting and common misconceptions

- Tool will not launch: check actual platform support, available memory, package compatibility and official installation guidance.
- Output differs from worked example: check data, versions, input formats, randomness and hidden model downloads before changing the answer key.
- Missing value: use a documented missing/error state, never zero by convenience.
- A framework reports success: separately check correctness, authorization, privacy and accessibility.
- Code or documentation appears current but will not import: use exact installed API reference; note **unverified syntax** where you only designed a workflow.
- Resource, account or access barrier: complete an honest paper equivalent and schedule separate device assessment.

**Safety boundary:** Tool execution has real side effects. Never allow unrestricted shell, payments, file deletion or arbitrary URL fetching in beginner agents.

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

**Official reference:** https://docs.langchain.com/oss/python/langchain/overview  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md) · [TODO](../TODO.md).  
**Review status:** Written lesson only; app-version execution, domain expertise review and actual novice test still pending.

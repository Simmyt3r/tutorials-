# SAC14: How Hugging Face Spaces Builds and Runs Model Demos

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Hugging Face Spaces, Gradio apps and Docker Spaces  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

Spaces connect a repository with a runtime, storage, hardware limits, deployment logs and a web application. Gradio creates interactive Python UIs, Docker Spaces can run custom containers, and static Spaces serve files. Pushing a commit can rebuild a Space. Current plan/hardware eligibility changes, so verify official documentation. Our mini exposes a **local HTML form and a fixed toy inference route**, with no Gradio runtime by default.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[Git repository]-->B[Build/runtime configuration]
 B-->C[Start UI server]
 C-->D[Visitor browser]
 D-->E[Inference/API endpoint]
 E-->F[Response + logs]
~~~

**Text equivalent:** A Git repository  → B Build/runtime configuration ; B → C Start UI server ; C → D Visitor browser ; D → E Inference/API endpoint ; E → F Response + logs . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC14` → `python Sacred/lab.py check SAC14` → `python Sacred/lab.py serve SAC14 --port 8765`
~~~

**Inspect:** `Sacred/_work/SAC14/` → site/index.html and space.json. All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

Root `/` displays a form; `/predict?text=good%20clear` returns a simple JSON prediction. No Hugging Face Space was actually created.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Open `space.json`, inspect `runtime=python_stdlib_http`, `gpu=false`, `public=false`. These are intentional defaults for ordinary computers.
2. Start `serve SAC14` on port 8765 and visit its root page. You should see a simple label, input and button in the browser.
3. Type `good clear` and select Check; the browser calls `/predict?text=...` and receives JSON. It doesn't display the prediction nicely because this minimalist form is not a full Gradio UI.
4. Inspect result `positive` and `method=fixed_rules_not_ml`. The **UI is working**, but this does not mean you trained an AI model.
5. Write a mock Space README/config with title, SDK, license, task, hardware expectation, public/private policy, state persistence and dataset sensitivity.
6. For a **real local Gradio version**, create a new isolated Python environment on a compatible computer, install an appropriate `gradio` release from PyPI, and place these lines in `app.py`: `import gradio as gr; demo = gr.Interface(lambda text: 'positive' if 'good' in text.lower() else 'neutral', inputs='text', outputs='text'); demo.launch(server_name='127.0.0.1', share=False)`. Run Python app.py from its folder; actual Gradio UI/version must be tested.
7. Compare Gradio local app, a Hub Space and a model inference endpoint. The same application can expose an API but deployment build controls still matter.
8. Plan a crash/restart test, no-GPU fallback, model memory cap, safe logs, input validation and user data policy. All are future operational requirements, not implemented by toy form.

## 6. Troubleshooting and recovery

Form submits but browser shows JSON: expected minimal demo behavior. Port conflict → change port. If Gradio install fails on old PCs, use the default stdlib route.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC14` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No real HF Git repo, Git/Xet, Space build pipeline, Gradio by default, accelerator/GPU, secrets, queue management, billing or public availability.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Build a second original Space mock for a safe filename checker, with UI, inference contract, license, README, privacy and a success/error test matrix.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** What extra infrastructure exists in a hosted Space that is absent when you run a Gradio file on your own computer?

**Expected reasoning:** Describe which state is durable, who authorizes operations, what a replay/failure looks like and what the miniature leaves unimplemented. Using a correctly verified test value does not justify generalizing to customer-scale services.

## 10. Assessment (30 points)

| Category | Points |
| --- | ---: |
| Define provider responsibilities | 5 |
| Diagram request/control flow accurately | 5 |
| Set up and verify the local mini | 5 |
| Complete independent changed-data task | 5 |
| Diagnose limits or a deliberate failure | 5 |
| Security, permissions and honest evidence | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30; claims of having executed software require real observed output, not copy-pasted example results.

## 11. Further reading

**Official documentation:** https://huggingface.co/docs/hub/en/spaces-overview  
**Next:** [SAC15](SAC15.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.

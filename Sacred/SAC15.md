# SAC15: How Model Inference Endpoints Turn Inputs Into Predictions

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Hugging Face Inference Endpoints, hosted model runtimes  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

Inference serving is the path from authenticated input to a chosen model version, resource allocation, prediction and bounded response. True systems manage model memory, batching, concurrency, latency, cold starts, GPU/CPU sizing, quotas and safe data handling. The demo intentionally calls a **fixed keyword rule** rather than executing or training a neural network; this is a serving-pattern lab, not a foundation model.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[API request]-->B[Validate text]
 B-->C[Load versioned model]
 C-->D[CPU or accelerator]
 D-->E[Prediction JSON]
 E-->F[Metering and monitoring]
~~~

**Text equivalent:** A API request  → B Validate text ; B → C Load versioned model ; C → D CPU or accelerator ; D → E Prediction JSON ; E → F Metering and monitoring . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC15` → `python Sacred/lab.py check SAC15` → `python Sacred/lab.py serve SAC15 --port 8765`
~~~

**Inspect:** `Sacred/_work/SAC15/` → inference.json. All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

The `/api/predict` endpoint returns JSON with deterministic keyword counts; no remote provider service is contacted.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Read `inference.json`, which contains the synthetic request `good clear instructions` and positive result, with `method=fixed_rules_not_ml`.
2. Start loopback server, then browse to `/api/predict?text=bad%20unclear` and expect a negative result with score counts. Test `good%20bad` to observe neutral tie.
3. Explain HTTP request path, URL encoding, response JSON and difference between synchronous response vs queued asynchronous inference.
4. Prepare a request schema with max text length, allowed encodings, optional model version, API authentication and safe retention. The toy API currently does **not enforce** production size/auth limits.
5. Design model-loading flow: Model Hub artifact → verify hash and license → load trusted format → warm runtime → pre/postprocess. A model card alone does not cause loading.
6. Compare CPU-only cost/latency goals with GPU-powered endpoint considerations, without inventing actual provider GPU quotas, inference price or performance.
7. Add conceptual health/readiness endpoints: alive process vs model actually loaded; `/health` only proves the toy handler responds.
8. For genuine ML inference, replace `toy_predict` with an independently validated local scikit-learn Pipeline trained on a public low-risk dataset, or a safely sourced model, then test model version and predictions. Do not deploy this toy as a sensitive classifier.

## 6. Troubleshooting and recovery

Unexpected classification may reflect simplistic word tokenization or ties; this is why the response always identifies the fixed-rule method.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC15` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No ML model training/loading, authentication, queue, batching, GPU, autoscaling, moderation, formal metering or secure audit logging.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Specify a low-risk document-category inference API including input validation, output version, no-sensitive-data policy, 5 tests, a mock provider bill and explicit non-ML boundary.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** Why might a model endpoint return HTTP 200 while still producing a harmful or unusable prediction?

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

**Official documentation:** https://huggingface.co/docs/hub/en/spaces-api-endpoints  
**Next:** [SAC16](SAC16.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.

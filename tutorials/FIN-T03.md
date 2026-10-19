# FIN-T03: Postman and curl: Inspect a Safe Local Verification API

**Module ID:** FIN-T03  
**Track / level:** FIN · Financial technology tools · L4 laboratory  
**Prerequisites:** [FIN02](FIN02.md), [FIN05](FIN05.md)  
**Target skill:** Complete a safe, auditable exercise with Python 3 standard library, curl or Postman. Local 127.0.0.1 only; do not expose to the public internet.  
**Estimated time:** 2–4 hours  
**Status:** Authored lab instructions; independent learner/environment-specific validation is pending.  
**Safety:** Only fake identities, harmless fixtures, test mode, and authorized accounts. Never use live funds, genuine card details or credentials in tutorial repositories.

## 1. Tool and finished result

This is a **local mock** and **not a real payment gateway**. Its JSON responses are deliberately untrusted fixtures used to practise reading and interpreting API results. In production, a provider verification request must be authenticated from your server, with secure network communication, account context, logs, abuse control and provider-specific validation.

**Result to produce:** working simulation or actual authorized local/sandbox exercise, traceable checklist, corrected answer and truthful status labels.

## 2. Flow diagram

~~~mermaid
sequenceDiagram
 participant Learner as curl or Postman
 participant Mock as 127.0.0.1 mock server
 Learner->>Mock: GET /verify/LAB-001
 Mock-->>Learner: success NGN 120000
 Learner->>Mock: GET /verify/LAB-002
 Mock-->>Learner: pending NGN 120000
 Learner->>Mock: GET /verify/LAB-003
 Mock-->>Learner: success NGN 110000
 Learner->>Learner: Compare all against order 120000
~~~

**Text equivalent:** The learner creates or imports fake transaction data, checks evidence against expected money/state values, handles rejected or duplicated outcomes, then reports discrepancies without fabricating execution.

## 3. Useful words

| Term | Meaning | Example |
| --- | --- | --- |
| HTTP GET | Read a resource without changing server state | GET /verify/ref |
| Status code | Protocol result of request | 200 or 404 |
| JSON | Structured text response | status and amount_minor |
| Loopback | Local-only network address | 127.0.0.1 |
| Mock | A controlled pretend API | Fixed transaction states |
| Verification policy | Required rules for accepting result | Correct reference, amount, status, currency |

## 4. Guided software practical

1. Create **mock_fin_api.py** in a safe folder. Paste the code:

~~~python
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import unquote
import json

FIXTURES = {
    "LAB-001": {"status": "success", "amount_minor": 120000, "currency": "NGN"},
    "LAB-002": {"status": "pending", "amount_minor": 120000, "currency": "NGN"},
    "LAB-003": {"status": "success", "amount_minor": 110000, "currency": "NGN"},
    "LAB-004": {"status": "success", "amount_minor": 120000, "currency": "USD"}
}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        prefix = "/verify/"
        if not self.path.startswith(prefix):
            self.send_error(404, "Unknown path")
            return
        ref = unquote(self.path[len(prefix):])
        data = FIXTURES.get(ref)
        if data is None:
            self.send_error(404, "Unknown reference")
            return
        body = json.dumps({"reference": ref, "data": data}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

print("Local-only mock: http://127.0.0.1:8765")
HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
~~~

2. In terminal A, run **python mock_fin_api.py** (or **py mock_fin_api.py** on Windows). Keep it open while testing. This program does not accept money, card details or webhook writes.
3. In terminal B run **curl http://127.0.0.1:8765/verify/LAB-001**. Expected JSON includes reference LAB-001, data.status **success**, amount_minor **120000** and currency **NGN**.
4. Repeat using **LAB-002**, **LAB-003** and **LAB-004**. Expected: LAB-002 pending; LAB-003 success but **wrong amount**; LAB-004 success but **wrong currency**. Call **LAB-404** and expect HTTP 404, not a successful charge.
5. If Postman is available, open it, create an **HTTP Request**, choose **GET**, paste the same local URL, select **Send**, inspect **Status**, **Headers** and **Body**. Repeat for all five references. Use a local collection rather than a public synchronized workspace if it would disclose information.
6. Create a manual table: reference, HTTP status, transaction status, amount match, currency match, verdict, and why. Define trusted order O-01 expected LAB-001 at 120000 NGN.
7. Test verification policy: HTTP 200 alone is **not** transaction success; even transaction success is rejected if reference, amount or currency does not match order.
8. Press **Ctrl+C** in terminal A to stop the local server. Do not expose its port via port-forwarding or a public tunnel.

## 5. Repeat the work together

Change LAB-002 to status failed (in a disposable copy) and show how your verdict changes. Failed and pending must both have fulfillment count 0, but customer messages differ.

## 6. Independent task with different numbers

Extend the fixture dictionary with LAB-005 valid ₦950 NGN. Write curl results and an independent verdict table for a new order expecting 95000 NGN. Add a 400/404 case and explain the difference between network/API errors and provider transaction outcomes.

**Deliverable:** The actual local source/workbook or redacted sandbox documentation if executed, plus test output and limitations. A paper-only route is valid for concepts but not certified software use.

## 7. Check your answer

For O-01, only LAB-001 can qualify on status/amount/currency if its reference is the trusted order reference. LAB-002 pending = hold; LAB-003 110000 = hold amount mismatch; LAB-004 USD = hold currency mismatch; LAB-404 = cannot verify, no fulfillment. A real provider verification also requires authenticated provenance, merchant context and once-only posting.

## 8. Troubleshooting table

| Symptom | Recovery |
| --- | --- |
| Port already used | Stop prior mock instance or change local port in script and URLs |
| Curl unavailable | Use Postman or a browser GET; document tool variant |
| JSON shows status success but amount mismatch | Reject as payable evidence for trusted order |
| HTTP 200 assumed paid | Inspect data.status and all trusted-order fields |
| Local server accessible to others | Bind only 127.0.0.1, never 0.0.0.0 for this lab |

## 9. Knowledge check and answers

1. What does 127.0.0.1 mean? **This machine's loopback address.** 2. Does HTTP 200 mean paid? **No.** 3. LAB-003 is accepted? **No, wrong amount.** 4. LAB-004 is accepted? **No, wrong currency.** 5. Can this mock verify real transactions? **No.**

## 10. Marking rubric

| Criterion | Points |
| --- | ---: |
| Correct purpose and concepts | 5 |
| Guided lab done or labelled simulation | 5 |
| Independent changed-data exercise | 5 |
| Verified expected outcomes | 5 |
| Safe recovery from common faults | 5 |
| Responsible data and accessibility handling | 5 |
| **Total** | **30** |

**Suggested threshold:** 24/30, and mandatory success for data confidentiality, no false success assertions, exact minor-unit accounting and once-only behavior where the skill calls for it.

## 11. Offline and inclusive option

Copy the synthetic inputs to paper, mark every request, event and decision clearly, calculate outputs with a basic calculator and provide a text description of each arrow in the diagram. Readable screenshots, high-contrast worksheets and keyboard alternatives should be offered where practical. **Never certify a paper exercise as execution of the named program.**

## 12. Links and author-verification record

**Prerequisites:** [FIN02](FIN02.md), [FIN05](FIN05.md)  
**Next:** [FIN-T04](FIN-T04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official references:** [Python HTTP server](https://docs.python.org/3/library/http.server.html), [curl manual](https://curl.se/docs/manual.html), [Postman send request](https://learning.postman.com/docs/sending-requests/requests/)

**Author verification:** Financial math and step descriptions were reviewed while writing; third-party sandbox credentials, desktop installs, learner assistive technology and independent end-to-end exercises have **not been executed or certified** by this authoring step.

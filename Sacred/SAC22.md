# SAC22: How Login Providers Manage Identity, Tokens and Session Expiry

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** Keycloak, Auth0 and managed OpenID Connect providers  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

Authentication answers 'who is the caller'; authorization answers 'what may they do'. Production identity services support secure credential handling, sessions, MFA, OIDC/OAuth2 flows, revocation, signing-key rotation, device protections and abuse monitoring. The mini generates a **local HMAC signature for a dummy token**; it's not JWT, OIDC or a secure login service.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart LR
 A[User identity]-->B[Authenticate safely]
 B-->C[Issue signed token]
 C-->D[API verifies signature]
 D-->E[Check expiry and claims]
 E-->F[Authorize requested action]
~~~

**Text equivalent:** A User identity  then B Authenticate safely  ; B then C Issue signed token  ; C then D API verifies signature  ; D then E Check expiry and claims  ; E then F Authorize requested action . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC22
python Sacred/lab.py check SAC22
~~~

**Result location:** `Sacred/_work/SAC22/`. Inspect `token.json and local-signing.key`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

A locally generated HMAC token verifies and contains a future expiry. No person logged in and no API access policy was enforced.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Open `token.json` and read `message`, `signature`, algorithm and training-only flag. Do not share the associated local-signing.key file, even though this example is disposable.
2. Explain signing versus encryption: HMAC authenticates bytes but does **not** conceal the message. The token text may be readable and must not contain passwords or private identifiers.
3. Explain expiration: the example includes an expiry Unix timestamp one hour after generation. Checker verifies expiry has not passed.
4. Describe verification process: read signed message, recompute HMAC with private secret, use constant-time comparison and compare current time to expiry.
5. Tamper with token message in an isolated copy while retaining old signature. The signature check must fail; don't modify code to accept a tampered signature.
6. Draw login, token issuance, API request, role check and logout/revoke flow. This mini omits the password login and revocation parts entirely.
7. Design role matrix Student can read own items, Reviewer can review assigned items, Admin can manage policy; UI hiding controls is not security.
8. State that real OAuth authorization code + PKCE/OIDC uses specialized protocols and validated libraries; never roll your own production authentication from this toy.
9. For a closer local IdP, consider an officially supported Keycloak dev container on a machine that can run it. Its development settings are not safe for Internet exposure.

## 6. Common problems and how to recover

Signature mismatch means tampering or wrong key; reject. Expired token should be rejected/reissued through real identity provider; don't extend the timestamp without new authorization.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC22` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No user directory, password hashing, MFA, OIDC, JWT, OAuth2, session revocation, signing-key rotation, replay mitigation or actual API authorizer.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Specify login/session design for fictional school resource app with three roles, MFA considerations, token expiry, revocation, 10 security tests and no real credentials.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why can a token be cryptographically valid yet still be unauthorized to view a particular student's record?

**Model answer direction:** Identify the security, scale, persistence and operational boundaries. Distinguish storing bytes or displaying JSON from a production service with customers, promises and consequences.

## 10. Assessment rubric

| Criterion | Marks |
| --- | ---: |
| Explain real platform architecture | 5 |
| Follow correct mini implementation | 5 |
| Independently change/test synthetic example | 5 |
| Inspect and report actual verification evidence | 5 |
| Identify production gaps and failures | 5 |
| Privacy, ethics, operations and documentation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. No production capability or hosted vendor equivalence is certified.

## 11. Official reference and continuation

**Documentation:** https://www.keycloak.org/documentation  
**Next:** [SAC23](SAC23.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.

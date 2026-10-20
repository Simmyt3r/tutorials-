# SAC20: How Cloudinary and Media Pipelines Store, Transform and Deliver Assets

**Collection:** Sacred · Understand cloud platforms and build a small version  
**Platform comparison:** Cloudinary and managed image/video services  
**Prerequisites:** [Sacred README](README.md) · [Exact command reference](COMMANDS.md)  
**Outcome:** Run a safe, small implementation, understand platform layers and document missing real-world safeguards.  
**Cost/access:** Default Python-standard-library route is local and free; optional cloud/Docker routes must be authorized and checked against current terms.  
**Time:** 3–6 hours (8–12 hours for the capstone)  
**Status:** Authored detailed guide. Provider account operations and independent learner testing are not asserted.

## 1. What the company actually provides

Media services accept uploads, store originals, derive versions (thumbnail, resize, crop, format), index metadata and deliver via CDNs with access and lifecycle controls. Upload signature, content scanning, storage quotas and ownership are not optional in a real product. SAC20 merely stores one **synthetic SVG** and a checksum. It does not run image transformations.

**Every cloud service needs separate concerns:** provisioning and account management (**control plane**), serving user requests (**data plane**), durable assets or computations, security/identity, measurement, support, lifecycle management and reasonable cost controls. Your miniature covers only the mechanism named here.

## 2. System architecture

~~~mermaid
flowchart TD
 A[User upload]-->B[Validate type/size]
 B-->C[Store original]
 C-->D[Create transforms]
 D-->E[Cache transformed asset]
 E-->F[Deliver to authorized viewer]
~~~

**Text equivalent:** A User upload  then B Validate type/size  ; B then C Store original  ; C then D Create transforms  ; D then E Cache transformed asset  ; E then F Deliver to authorized viewer . It is a conceptual workflow, not a claim about any company's proprietary implementation.

## 3. Set up a mini version, exactly

From the **Tutorials repository root** run the following, one line at a time. On Windows replace `python` with `py` if that is your configured Python launcher; on Linux/macOS use `python3` if needed. Python 3.10+ is required.

~~~sh
python Sacred/lab.py run SAC20
python Sacred/lab.py check SAC20
~~~

**Result location:** `Sacred/_work/SAC20/`. Inspect `media/sample.svg and media.json`. This directory is local generated work and ignored by Git. No real account, domain, password, payment or GPU is required.


## 4. What successful verification means

A checksum verifies the integrity of original synthetic SVG only. No thumbnail or upload network service is created.

`check` verifies the miniature's manifest hashes and a specific local invariant. It **does not** certify real platform access, application security, performance, production tenancy or external connectivity. Record actual version, output and PASS/FAIL/NOT RUN.

## 5. Guided practical, one operation at a time

1. Open `media/sample.svg` in a text editor; it contains simple vector shapes and the word Lab, no photographs of real people.
2. Open `media.json` and verify SHA256 matches synthetic image. Note `real_image_transform: false`.
3. Design upload entry: user authenticated; allowed MIME/format; bounded file size; validate content signature; isolate staging; malware scan where appropriate; store immutable original.
4. Explain thumbnail transformations with fictional request resize 64×64→32×32. This lab doesn't execute transformation: a metadata change cannot create a real resized file.
5. For actual image processing, use authorized Pillow or ImageMagick installed on a local compatible PC; re-open the transformed image and verify its dimensions, EXIF removal and legibility. Do not treat the SVG mini output as proof.
6. Distinguish local disk path, object storage key, CDN URL and signed access token. Guessable URL is not reliable privacy protection.
7. Describe optimization: WebP/AVIF where supported, responsive sizes, lazy loading, quality/performance tradeoffs and original preservation.
8. Model moderation and legal/privacy review for any identifiable student images before public distribution; do not build a gallery that defaults to unrestricted access.
9. Write retention and deletion policy: original, derivatives, CDN cache purge, storage object lifecycle and backup interactions.

## 6. Common problems and how to recover

Corrupted hash: investigate bytes and revision. SVG scripts/untrusted content: use sanitization and safe rendering policies; do not allow arbitrary user SVG in a public service unreviewed.

Treat generated `_work` as disposable. If a practice edit breaks the checksum, describe why before running `python Sacred/lab.py run SAC20` again. This reset may overwrite only the synthetic working artifacts, not a production application.

## 7. What the real platform has that this one lacks

No upload endpoint, actual image transformations, EXIF review, video pipeline, signed URLs, CDN, storage quota, account roles or content moderation.

For a real public product, require isolation, credential management, auditable access control, monitoring, backups, policies, independent testing and an approved owner. Never expose this mini service through port forwarding or a public tunnel.

## 8. Independent assignment

Draw and specify secure media flow for a fictional student portfolio, including original/thumbnail, permitted privacy, transforms, audit log, CDN invalidation and six tests.

**Submission format:** A Markdown report with diagram and its text alternative, actual files/console evidence if created, at least six tests (expected, observed, PASS/FAIL/NOT RUN), one failure investigation and an explanation of what is still simulated. A hypothetical plan cannot earn hands-on execution marks.

## 9. Self-test with answer guidance

**Question:** Why is storing image metadata and a public URL not sufficient to build a secure media hosting service?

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

**Documentation:** https://cloudinary.com/documentation/image_upload_api_reference  
**Next:** [SAC21](SAC21.md)  
**Lab index:** [Sacred README](README.md)

**Current-platform note:** Service features, plans, pricing, APIs and documentation can change. Confirm official requirements before using actual cloud services or creating paid resources.

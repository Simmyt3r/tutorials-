# DEV03: Containers, Configuration and Safe Lab Deployment

**Module ID:** DEV03  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [DEV02](DEV02.md), [F06](F06.md), [CSC07](CSC07.md)  
**Practical outcome:** Build a tiny container from reviewed files, publish its port to local loopback only, verify the response and understand the limits of containers.  
**Estimated time:** 3–5 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Written lesson with scoped local verification; container, platform and novice review pending  
**Last tested:** 28 October 2026, selected local Git/Python/HTTP/SQLite routes; see verification record. No independent learner or container execution claimed.

## 1. What you will learn

Build a tiny container from reviewed files, publish its port to local loopback only, verify the response and understand the limits of containers.

## 2. Map of the workflow

~~~mermaid
flowchart TD
  Source[Reviewed source] --> Image[Build image]
  Image --> Container[Local container]
  Port[127.0.0.1 host port] --> Container
  Container --> Check[HTTP smoke check]
  Check --> Decision{Correct version?}
  Decision -->|No| Stop[Stop and inspect image/config]
  Decision -->|Yes| Record[Record build and test evidence]
~~~

**Text alternative:** Build an image from reviewed source, run it in a local container, test through a loopback-only port, and record success or investigate failures.

## 3. Key vocabulary

| Term | Meaning | Example |
| --- | --- | --- |
| Image | Immutable-style packaged filesystem and startup instructions | tagged demo image |
| Container | Running instance created from an image | demo web process |
| Dockerfile | Instructions for building an image | FROM, COPY, CMD |
| Port mapping | Host endpoint connected to a container port | 127.0.0.1:8080 to 8000 |
| Infrastructure as code | Reviewed configuration defining infrastructure | versioned lab definition |

## 4. Why this matters

Packaging code and configuration separately helps repeat a deployment. Containers **do not remove the need** for patching, isolation boundaries, permissions, secrets and backups.

## 5. Guided lab: disposable static site

**Needs:** a computer with Docker Engine or Docker Desktop installed, permission to run containers and available local disk space. Docker downloads the base image once, so the first build needs internet. No account or cloud deployment is required for this lab. If Docker is unavailable, use the paper simulation.

In a new folder create **`index.html`**:

~~~html
<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Lab Service</title>
<h1>DEV03 lab service</h1><p>Release A</p>
</html>
~~~

Create **`Dockerfile`**:

~~~dockerfile
FROM python:3.12-slim
WORKDIR /srv
COPY index.html /srv/index.html
USER 10001
EXPOSE 8000
CMD ["python", "-m", "http.server", "8000", "--bind", "0.0.0.0"]
~~~

Create **`.dockerignore`**:

~~~text
.git
.env
.env.*
*.pem
__pycache__/
~~~

From that exact folder, run:

~~~bash
docker build -t dev03-lab:a .
docker run --rm --name dev03-lab -p 127.0.0.1:8080:8000 dev03-lab:a
~~~

Open `http://127.0.0.1:8080` in your browser. **Expected:** "DEV03 lab service" and "Release A". Stop the container with Ctrl+C in its running terminal.

**Port safety:** The host bind address `127.0.0.1` requests loopback publication; observe the engine-version and network assumptions below. An `EXPOSE` line by itself does not publish a port. Do not remove local-only binding just to make the demo public.

### Repeatable HTTP smoke check and container evidence

Save the following as `smoke.py` outside the served directory. Run `python smoke.py http://127.0.0.1:8080/ "Release A"` in a second terminal while A runs; repeat with B and its expected marker. Exit 0 means HTTP 200 plus the expected marker; a network error or wrong version exits nonzero. Inspect the page separately for layout/accessibility: this script checks response bytes only.

```python
import sys
import urllib.error
import urllib.request
from urllib.parse import urlsplit

if len(sys.argv) != 3:
    raise SystemExit('usage: python smoke.py URL EXPECTED_MARKER')
url, expected = sys.argv[1:]
parts = urlsplit(url)
if parts.scheme != 'http' or parts.hostname != '127.0.0.1' or parts.username or parts.password:
    raise SystemExit('this lab accepts only http://127.0.0.1 URLs')
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
try:
    with opener.open(url, timeout=3) as response:
        body = response.read(65537)
        if response.status != 200 or len(body) > 65536 or expected.encode('utf-8') not in body:
            raise SystemExit('FAIL: status, response size or version marker differs')
except (urllib.error.URLError, TimeoutError, OSError) as error:
    raise SystemExit(f'FAIL: {type(error).__name__}')
print(f'PASS: HTTP 200 contains {expected}')
```

Before starting, run `docker version` and record the **server** version. This lesson assumes a current supported engine and ordinary bridge/NAT configuration, without custom direct routing. Docker documents that releases older than 28.0.0 can allow same-L2 hosts to reach ports published to localhost; use an updated authorized engine for a local-only lab. See [Docker port-publishing documentation](https://docs.docker.com/engine/network/port-publishing/). Loopback publication is not a substitute for auditing host/network configuration.

With the named container running, these read-only commands provide identity evidence:

```bash
docker image inspect dev03-lab:a --format '{{.Id}}'
docker inspect dev03-lab --format '{{.Image}}'
docker port dev03-lab
```

Expected: the two image IDs agree for A, and the mapping includes `127.0.0.1:8080`. Record actual values, not copied sample digests. Stop A with Ctrl+C before running B. After stopping, rerun the smoke check: it should fail unless another process owns the port; inspect ownership rather than assuming success is your container. The broad claim “unmapped port is unreachable” needs scope: the Docker host or containers on the same bridge can have direct access to container ports. No published port means no published host endpoint, not universal network isolation.

No-Docker execution route: save the supplied HTML in an otherwise empty `site/` directory and run `python -m http.server 8080 --bind 127.0.0.1 --directory site`. Run the same smoke script, change A to B, verify each marker and stop with Ctrl+C. Report this as a local HTTP test; it does not prove the image built, container permissions worked or Docker isolated the service. The Docker base tag can change; record the actual image identity and review a digest pin for reproducible builds. This lab uses a development static server and does not define a production hosting configuration.

## 6. Guided release variation

Change text to "Release B", build as `dev03-lab:b`, run it on the same local port **after stopping A**, and confirm the browser shows B. Keep the A image available as a known-good reference. Record which content/version each image actually serves.

## 7. Independent task

For an invented school notice page, create two releases, a simple environment/configuration table, and a step-by-step local smoke-test log. Demonstrate that an incorrect host port or missing file causes a **visible failure**. Do not attempt any real deployment.

## 8. Answer key / expected output

| Test | Expected |
| --- | --- |
| A image started and port mapped | Browser displays Release A |
| B image started after A stopped | Browser displays Release B |
| No running container | Browser cannot reach the lab page |
| Unmapped port | No published host endpoint; direct container access depends on network configuration |
| Rebuild from unchanged source | Same page content, though image metadata/digest can differ without fully pinned dependencies |

## 9. Troubleshooting

| Problem | Recovery |
| --- | --- |
| `docker` not found | Install Docker using official platform instructions or use offline flow |
| Port 8080 already allocated | Stop the lab's old container or choose another unused loopback port |
| Base image download fails | Check connectivity; do not disable security to bypass restrictions |
| Wrong page appears | Check container name, image tag, rebuild and browser cache |
| File contains secrets | Stop build; remove secret from build context and rotate if exposed |

## 10. Mini-project

Design a two-environment architecture for a mock event registration page. Mark where source, image, host-only port, config, test results and approval evidence live. Keep every artifact local.

## 11. Knowledge check with answers

1. **Image versus container?** Image is a package; container is its running instance.
2. **Does EXPOSE publish a port?** No.
3. **Why local loopback binding?** It limits accidental network exposure for this lab.
4. **Why .dockerignore?** It reduces unwanted build-context content.
5. **Why keep a known-good image?** To compare and recover after a bad local release.

## 12. Offline alternative

Draw the Dockerfile → image → container → browser path; hand-trace release A/B and specify the smoke-check evidence you would need. Do not claim the container was executed when it was not.

## 13. Assessment rubric (30 points)

| Criterion | Points |
| --- | ---: |
| Explains the concept and boundary | 5 |
| Follows the guided task or accurate simulation | 5 |
| Repeats independently with changed data | 5 |
| Records valid observable evidence | 5 |
| Diagnoses mistakes and outlines recovery | 5 |
| Handles safety, privacy and communication | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; **critical condition:** never mark mastery if it relies on fabricated execution/restore evidence or unsafe access. Accessible paper reasoning may demonstrate concepts but cannot prove successful live deployment or restoration.

## 14. Recap and onward path

**Previously:** [DEV02](DEV02.md), [F06](F06.md), [CSC07](CSC07.md)  
**Next:** [DEV04](DEV04.md)  
**Capstone:** [DEV-C](DEV-C.md) (requires all DEV01–DEV05)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Further reading:**
- [GitHub Actions and workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Docker official documentation](https://docs.docker.com/)
- [Python standard library](https://docs.python.org/3/library/)

**Author verification:** See the scoped verification record below. Independent novice/platform validation remains pending.



**Verification record (28 October 2026):** Executed local Git tagging, placeholder ignore checks and heading-change revert; five strict calculator tests plus a deliberately failing assertion; ZIP rebuild equality, unpacked tests and dirty-source build refusal; loopback HTTP A/B markers, wrong-marker and stopped-server failures; and the isolated SQLite integrity/row/compatibility restore drill. Checked supplied metric arithmetic, Python syntax and Markdown fences. Docker is unavailable in the verification environment: image build/run, container networking, hosted Actions execution, independent novice use and cross-platform behavior remain unverified. The local HTTP route is not container evidence.

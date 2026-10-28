# NET-C: Capstone: Plan, Deploy and Recover a Safe Sample Service

**Module ID:** NET-C  
**Track:** Networking, Cloud and Operations · Level 4 capstone  
**Prerequisites:** [NET01](NET01.md), [NET02](NET02.md), [NET03](NET03.md), [NET04](NET04.md), [NET05](NET05.md)  
**Outcome:** Build and locally serve a supplied static portal, detect broken links/data and demonstrate a scoped restore with an honest release evidence record.  
**Time:** 8–12 hours  
**Status:** Written tutorial with scoped local checks; classroom, Windows, browser and real infrastructure validation pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart TD
 A[Scope and diagram]-->B[Source and safety plan]
 B-->C[Backup and deploy]
 C-->D[Health and permissions test]
 D-->E[Simulate failure]
 E-->F[Rollback/restore and report]
~~~

**Text description:** Define scope and source, verify backup inputs, serve locally, check health/permissions, inject isolated faults, then restore and report actual evidence.

## 3. Beginner vocabulary

**Capstone** integrates independently learned concepts. **Service map** shows client, domain, server and storage. **Runbook** specifies actions under normal/failure conditions. **Acceptance gate** is measurable release criterion. **Recovery drill** attempts an actual return to known state.

## 4. Guided practical from zero

1. Define fictional **Study Note Portal** with three public static lessons and one invented checklist file. Do not build real account/payments/identity collection in this capstone.
2. Draw phone/browser resolves a name via DNS, then connects over TLS to a hosted static page/data; the supplied local route uses loopback HTTP without DNS/TLS. Mark who owns each component, expected failures and whether user can access offline material.
3. Create local directory structure including public/index.html, public/lessons/, public/sample-data.json, README.md and TESTS.md. If no code editor available, design exact structure and file contents on paper.
4. Define content of three invented lessons with clear headings, printable text and no third-party unlicensed media.
5. Put source in disposable Git repository with first commit and a reviewable tiny later change. Check no private passwords or .env values enter version control.
6. Draft deployment route: local static server first; optional approved static host if accounts available. HTTPS and domain setup are provider-specific and must be genuinely observed.
7. Make a backup: copy and/or version source and sample JSON to an authorized separate location; document access, restoration steps, retention and owner. Do not say backup "works" unless a restore was actually performed.
8. Prepare eight tests: home loads, all links work, sample data correct, phone width, keyboard nav, no credential leak, offline behavior explicitly supported or not, and restore drill. Record PASS/FAIL/NOT RUN.
9. Run a simulated deployment fault: broken link in v2. Test that failure and restore previous working copy or Git commit; compare contents to baseline. A code-only rollback cannot guarantee database repair if one existed.
10. Write hypothetical recovery goals RPO 24h and RTO 4h with explicit caveat they are illustrative targets. Measure actual drill separately.
11. Produce runbook: how to start/stop, inspect logs, communicate error, roll back, recover data and record decision.
12. Deliver original source (if built), diagram and text alternative, test log, backups/restore evidence, security/rights note and a five-minute beginner demo. Separate authored, run and pending work honestly.

### Exact local starter: no hosting account needed

Use Python 3.12+ for this route; record your actual version. In a new empty owned project folder save the following as `make_portal.py` and run `python make_portal.py`. It refuses to overwrite existing target files. The public tree contains **public synthetic data only**; Git metadata, logs, backups, checker and operator files stay outside `public/`. The generator itself is a tool, not a public asset.

```python
import json
from pathlib import Path

head = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Study notes</title><body><main>'
lessons = [('network', 'Networks', 'DNS name lookup and routing are separate.'),
           ('files', 'Files', 'Use an owned folder and check paths before edits.'),
           ('recovery', 'Recovery', 'Restore a separate copy and verify expected content.')]
files = {}
links = ''.join(f'<li><a href="lessons/{slug}.html">{title}</a></li>' for slug, title, text in lessons)
files['public/index.html'] = head + '<h1>Study Note Portal A</h1><ul>' + links + '</ul><p><a href="sample-data.json">Public practice data</a></p></main></body></html>'
for slug, title, text in lessons:
    files[f'public/lessons/{slug}.html'] = head + f'<h1>{title}</h1><p>{text}</p><a href="../index.html">Home</a></main></body></html>'
files['public/sample-data.json'] = json.dumps([{'id':f'L{i:02}', 'title':title} for i, (_, title, _) in enumerate(lessons, 1)]) + '\n'
files['README.md'] = 'PRACTICE ONLY: public synthetic portal. Start: python -m http.server 8080 --bind 127.0.0.1 --directory public. Stop: Ctrl+C. No TLS, login, private state or offline cache.\n'
files['TESTS.md'] = 'Record expected, observed, PASS/FAIL/NOT RUN, tool version and timestamp for each acceptance test. No executed outcome is prefilled.\n'
if any(Path(name).exists() for name in files):
    raise SystemExit('existing target: choose a new empty project folder')
for name, content in files.items():
    target = Path(name)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')
print('created four HTML pages, public three-row JSON, README and TESTS')
```

Save this second program as `check_site.py` in the project root. Run `python check_site.py public`. It validates the exact starter contract; keep intentional extensions separate until you update and justify the contract. It rejects symlinks, unexpected public files and nonlocal link paths; it does not search arbitrary application code for credentials or validate every HTML feature.

```python
import json
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.hrefs.extend(value for key, value in attrs if key == 'href')

def check(folder):
    root = Path(folder).resolve()
    expected = {'index.html', 'lessons/network.html', 'lessons/files.html',
                'lessons/recovery.html', 'sample-data.json'}
    if not root.is_dir():
        raise ValueError('public directory missing')
    entries = list(root.rglob('*'))
    if any(p.is_symlink() for p in entries):
        raise ValueError('symlinks are outside this lab contract')
    actual = {p.relative_to(root).as_posix() for p in entries if p.is_file()}
    if actual != expected:
        raise ValueError('public file inventory differs')
    count = 0
    for name in sorted(expected):
        if not name.endswith('.html'):
            continue
        path = root / name
        text = path.read_text(encoding='utf-8')
        if '<h1>' not in text or 'lang="en"' not in text:
            raise ValueError('required heading/language marker missing')
        parser = Links()
        parser.feed(text)
        if not parser.hrefs:
            raise ValueError('page has no links')
        for href in parser.hrefs:
            if not href:
                raise ValueError('blank href')
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or parts.query or parts.fragment:
                raise ValueError('only plain local paths are in this contract')
            decoded = unquote(parts.path)
            if not decoded or decoded.startswith('/') or '\\' in decoded:
                raise ValueError('invalid local path')
            target = (path.parent / decoded).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                raise ValueError('missing or out-of-scope link: ' + href)
            count += 1
    data = json.loads((root / 'sample-data.json').read_text(encoding='utf-8'))
    expected_data = [{'id':'L01','title':'Networks'}, {'id':'L02','title':'Files'},
                     {'id':'L03','title':'Recovery'}]
    if data != expected_data:
        raise ValueError('synthetic data differs')
    print(f'PASS: four HTML pages, {count} local links, three expected records')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python check_site.py PUBLIC_FOLDER')
    try:
        check(sys.argv[1])
    except (OSError, ValueError) as error:
        raise SystemExit('FAIL: ' + str(error))
```

Expected: four HTML pages, seven local links, three records. Before serving, verify that only the five expected files exist under `public/`, with no symlinks or private material. From the project root run:

```bash
python check_site.py public
python -m http.server 8080 --bind 127.0.0.1 --directory public
```

In another terminal/browser visit `http://127.0.0.1:8080/`, each linked lesson and the public JSON. Expected: HTTP 200 with Portal A, the three lesson headings and exactly the expected three records. Stop using Ctrl+C. If 8080 is occupied choose another unused local port and record it; do not stop unknown processes. This is local HTTP, not DNS/TLS/cloud validation. Python's development server is [not recommended for production](https://docs.python.org/3.12/library/http.server.html); serve only this owned public tree. It follows symlinks, which is why the lab explicitly excludes them.

### Recovery procedure and ten-case acceptance register

After a successful baseline, stop the server and copy `public/` to a **new** sibling `backup-public/` outside the served directory. Use a file manager, Bash `cp -R public backup-public` after checking the destination does not exist, or PowerShell `Copy-Item public backup-public -Recurse` with the same check. Run `python check_site.py backup-public`. This same-machine copy is a lab recovery source, not independent disaster-resistant storage.

Inject one fault at a time: replace the homepage link `lessons/network.html` with `lessons/missing.html`; the checker must fail and that HTTP path should return 404. Preserve the failure output and changed file. Restore by copying the known-good backup to a new `restored-public/`, check it, stop the failed server and start with `--directory restored-public`; confirm Portal A and every target again. Do not overwrite the failed copy. A second fault uses a separate disposable copy with `sample-data.json` reduced to two rows: content validation must fail even if HTTP returns 200. Compare every restored file byte-for-byte with the baseline backup (or record per-file SHA-256) and record actual elapsed restore/check time. Do not label it full RTO or claim 24-hour RPO was measured.

| Test | Expected result / evidence |
| --- | --- |
| 1 home/version | HTTP 200 and Portal A marker |
| 2 lesson navigation | all three lessons and Home links resolve |
| 3 public JSON | three exact ID/title records |
| 4 narrow display | readable at phone width; observe in browser, otherwise NOT RUN |
| 5 keyboard | links reachable and activatable in sensible order; otherwise NOT RUN |
| 6 public inventory | checker accepts only five intended files; manual secret/content review still required |
| 7 offline scope | no service worker/cache guarantee; downloaded files may open locally, server stop is not offline support |
| 8 broken-link fault | checker nonzero and actual missing-path HTTP 404 |
| 9 data-loss fault | two-row JSON rejected, despite possible HTTP 200 |
| 10 restoration | separate restored tree matches baseline bytes, checker passes and HTTP checks rerun |

Record expected/observed/status, source commit, timestamp and environment. A checker PASS is not a browser accessibility PASS. Keep the independent three-page variation and 100-point rubric below; the supplied reference is a guided starting point, not independent mastery. A peer should follow your runbook and identify a failure/recovery step without hidden instructions; record whether this handoff occurred.

## 5. Guided variation

During drill, the website works but sample-data.json is missing after rollback. Explain why code health and data restoration are separate tests.

## 6. Independent challenge

Build or fully plan an accessible, three-page public practice portal and complete a 10-test release/recovery protocol, including two controlled failure cases, permission map and explicit evidence status.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

Successful implementation requires a functioning service **and** independently observed recovery. A paper capstone can earn architecture marks but not operational deployment/recovery marks.

## 8. Faults and troubleshooting

Production site used accidentally → stop; secrets exposed → rotate; restore copies corrupted file → verify comparison; no rollback owner → assign; only screenshot → insufficient actual run evidence.

## 9. Five questions with answers

What is DNS? Name lookup. Is restore automatically proved by backup? No. What does CI check? Declared tests. Is simulated RTO measured uptime? No. Should demo contain private data? No.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Correct architecture and scope | 15 |
| Security and permissions | 20 |
| Repeatable source and deployment | 20 |
| Backup/rollback and observed tests | 20 |
| Accessibility and explanations | 15 |
| Evidence honesty and communication | 10 |
| **Total** | **100** |

**Suggested mastery:** 80/100. Written design work must not be misreported as an operationally deployed, tested service.

## 11. Offline and low-resource route

Draw topology and labelled sample files without connecting to any network. Use printed command/output examples and include a text alternative for the diagram. Record NOT RUN for actual terminal/deployment tests.

## 12. Progression and sources

**Next:** [NET-T01](NET-T01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.



**Scoped verification (28 October 2026):** Executed supplied subnet calculations, Bash file copy/rename/compare and named-file cleanup, JSON restore plus changed-backup failure, portal generation/overwrite refusal, link/data/public-inventory checks, local HTTP responses and broken-link 404, separate-tree byte comparison and post-restore HTTP checks, and Git stage/branch/commit/revert. Checked fictional cost arithmetic, Python syntax and Markdown fences. Windows/PowerShell, browser layout/keyboard/accessibility, real DNS/TLS/router/cloud behavior, independent backup storage and learner handoff remain unverified. Local HTTP/content recovery is not production deployment or full RPO/RTO evidence.

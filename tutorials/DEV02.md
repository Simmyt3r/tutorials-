# DEV02: CI Checks, Dependency Safety and Build Artifact Evidence

**Module ID:** DEV02  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [DEV01](DEV01.md), [F07](F07.md), [CSC07](CSC07.md)  
**Practical outcome:** Write a small local test, explain a least-privilege CI workflow, review dependencies, and record the identity of a test artifact.  
**Estimated time:** 2–4 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Written lesson with scoped local verification; container, platform and novice review pending  
**Last tested:** 28 October 2026, selected local Git/Python/HTTP/SQLite routes; see verification record. No independent learner or container execution claimed.

## 1. What you will learn

Write a small local test, explain a least-privilege CI workflow, review dependencies, and record the identity of a test artifact.

## 2. Map of the workflow

~~~mermaid
flowchart TD
  Change[Proposed change] --> CI[Automated tests and reviews]
  CI --> Gate{All required checks pass?}
  Gate -->|No| Fix[Correct code or dependency]
  Fix --> CI
  Gate -->|Yes| Build[Build and identify artifact]
  Build --> Review[Human approval before release]
~~~

**Text alternative:** Run checks after a proposed change. Failed checks return for correction, while passing checks lead to a versioned artifact and a human release decision.

## 3. Key vocabulary

| Term | Meaning | Example |
| --- | --- | --- |
| CI | Continuous integration; repeatable checks for each change | test on pull request |
| Dependency | Library/action required by project | an imported package |
| Lockfile | Recorded package resolution | requirements lock or equivalent |
| Artifact | Output produced by a build | tested zip or image |
| Hash | Content fingerprint | SHA-256 digest |

## 4. Why this matters

Manual tests are easy to forget. CI repeats checks after a change. A **green badge is not a safety guarantee**: test coverage, dependency provenance, permission scope and human review still matter.

## 5. Guided lab: local test first

Create the following two files in an **empty practice folder**.

**`calculator.py`**

~~~python
def total(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError("Negative values are not allowed")
    return price * quantity
~~~

**`test_calculator.py`**

~~~python
import unittest
from calculator import total

class TestTotal(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(total(250, 3), 750)

    def test_zero(self):
        self.assertEqual(total(250, 0), 0)

    def test_reject_negative(self):
        with self.assertRaises(ValueError):
            total(-1, 2)

if __name__ == "__main__":
    unittest.main()
~~~

Open a terminal in that folder:

~~~bash
python -m unittest discover -v
~~~

**Expected:** three tests pass. Change the expected basic total temporarily to `751`; the test must fail. Restore `750` and rerun. Failing deliberately in a local lab teaches why a check must block a release.

### Define the input contract before expanding tests

The simple calculator above accepts values Python can compare and multiply; it is not a complete money API. For the independent receipt exercise replace `calculator.py` with this stricter contract: price is a nonnegative integer in **kobo**, quantity is a nonnegative integer, and booleans are rejected. No floating-point currency or implicit text conversion is allowed.

```python
def total(price, quantity):
    if type(price) is not int or type(quantity) is not int:
        raise TypeError('price and quantity must be integers')
    if price < 0 or quantity < 0:
        raise ValueError('negative values are not allowed')
    return price * quantity
```

Extend `test_calculator.py` with these methods inside `TestTotal`; retain the existing three tests:

```python
    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            total(100, -1)

    def test_reject_nonintegers(self):
        for args in [('100', 2), (100.0, 2), (True, 2), (100, False)]:
            with self.subTest(args=args), self.assertRaises(TypeError):
                total(*args)
```

Expected: five tests pass. Use the deliberately wrong expected 751 to confirm a nonzero test exit, then restore 750. Passing zero discovered tests must not count as release evidence; record both the executed test count and result.

### Create and identify the tested artifact

After a successful test run and a clean, committed source tree, save this as `build_artifact.py` in the lab project, commit it too, and run `python build_artifact.py`. It refuses uncommitted or untracked files; outputs go to an ignored `dist/` folder. Add `dist/` and `__pycache__/` to `.gitignore` before the clean commit. Only the two explicit source files enter the ZIP, so a local `.env` is never collected by a wildcard.

```python
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

if subprocess.check_output(['git', 'status', '--porcelain']).strip():
    raise SystemExit('commit or deliberately ignore outstanding lab files first')
commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
output = Path('dist')
output.mkdir(exist_ok=True)
archive = output / 'calculator.zip'
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_STORED) as bundle:
    for name in ('calculator.py', 'test_calculator.py'):
        info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
        info.external_attr = 0o100644 << 16
        bundle.writestr(info, Path(name).read_bytes())
manifest = {'source_commit': commit,
            'artifact': archive.name,
            'sha256': hashlib.sha256(archive.read_bytes()).hexdigest()}
(output / 'manifest.json').write_text(json.dumps(manifest, sort_keys=True) + '\n', encoding='utf-8')
print(json.dumps(manifest, sort_keys=True))
```

Rebuild unchanged source and compare the recorded hashes. Extract the ZIP into a new empty directory and rerun the five tests there. The manifest identifies source and bytes but is unsigned and can itself be altered; it is not a trusted attestation or proof of deployment. This local build script does not run tests for you; failed tests still block promotion under the checklist.

Dependency record for this example: Python standard library only; no pip packages or lockfile required. Record interpreter version, approved action references and review date. The workflow above uses readable mutable tags as an introductory example. Before enabling it in an application, resolve and review full action commit SHAs in their original repositories and use those references. Keep pull-request checks without deployment secrets; do not change to a privileged trigger just to make an untrusted PR run. See [GitHub's secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use).

## 6. Guided CI example (read before enabling)

A GitHub Actions workflow for a suitable repository could be saved as `.github/workflows/python-checks.yml`. **This repository does not automatically run this workflow simply because it appears in a tutorial.**

~~~yaml
name: Python checks
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v6
        with:
          python-version: '3.12'
      - name: Run unit tests
        run: python -m unittest discover -v
~~~

For a real application, pin third-party actions to **reviewed commit SHAs**, restrict token scopes, protect the release branch, and add applicable dependency/license/security checks. Avoid installing unreviewed code from a pull request with privileged credentials.

**Dependency review checklist:** list direct/transitive packages → inspect release/advisory information → pin or lock approved versions → document update/test → recheck licensing and provenance. "Latest" is not a substitute for review.

## 7. Independent task

Write a five-check CI specification for a fictional **receipt calculator**, including a normal-case test, zero-value test, rejected negative case, dependency review, and artifact identity. Show an example log with one failing check and the rule for promotion.

## 8. Worked answer / expected results

For `total(400, 4)` the expected answer is `1600`; for `total(400, 0)` it is `0`; for `total(-2, 3)` it is an error. A failed test stops promotion. To identify a sample artifact, calculate its SHA-256 using a platform tool, record the actual digest and the source commit. Never invent a digest.

## 9. Troubleshooting

| Problem | What to check |
| --- | --- |
| "Ran 0 tests" | Name file `test_*.py` and run from its folder |
| Tests pass locally but fail in CI | Compare Python version, paths and dependencies |
| Actions are from untrusted sources | Review maintainer/version and pin tested SHAs |
| A test fails only sometimes | Check time/state/network assumptions and isolate the dependency |

## 10. Mini-project

Draft a CI/release checklist for a mock school-registration service. Include authorization checks, duplicate submission, bad input, and privacy-safe test data.

## 11. Knowledge check with answers

1. **What does CI do?** Automatically reruns configured checks on changes.
2. **What happens when a required test fails?** Stop promotion and investigate.
3. **Does a hash prove an artifact is safe?** No; it helps identify bytes, not trustworthiness.
4. **Why lock dependencies?** To improve repeatability and constrain unexpected changes.
5. **Why least privilege?** A compromised check should have minimal authority.

## 12. Offline route

Use the supplied Python files without GitHub, or trace the three tests by hand. Draw a paper CI gate with clear pass/fail paths.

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

**Previously:** [DEV01](DEV01.md), [F07](F07.md), [CSC07](CSC07.md)  
**Next:** [DEV03](DEV03.md)  
**Capstone:** [DEV-C](DEV-C.md) (requires all DEV01–DEV05)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

**Further reading:**
- [GitHub Actions and workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Docker official documentation](https://docs.docker.com/)
- [Python standard library](https://docs.python.org/3/library/)

**Author verification:** See the scoped verification record below. Independent novice/platform validation remains pending.



**Verification record (28 October 2026):** Executed local Git tagging, placeholder ignore checks and heading-change revert; five strict calculator tests plus a deliberately failing assertion; ZIP rebuild equality, unpacked tests and dirty-source build refusal; loopback HTTP A/B markers, wrong-marker and stopped-server failures; and the isolated SQLite integrity/row/compatibility restore drill. Checked supplied metric arithmetic, Python syntax and Markdown fences. Docker is unavailable in the verification environment: image build/run, container networking, hosted Actions execution, independent novice use and cross-platform behavior remain unverified. The local HTTP route is not container evidence.

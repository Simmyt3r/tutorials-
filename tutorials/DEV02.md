# DEV02: CI Checks, Dependency Safety and Build Artifact Evidence

**Module ID:** DEV02  
**Track / level:** DEV · DevOps, DevSecOps and reliability · L4  
**Prerequisites:** [DEV01](DEV01.md), [F07](F07.md), [CSC07](CSC07.md)  
**Practical outcome:** Write a small local test, explain a least-privilege CI workflow, review dependencies, and record the identity of a test artifact.  
**Estimated time:** 2–4 hours with independent practice  
**Access:** Free local commands when tools are installed; a computer is recommended; paper alternative below. Provider download may require internet.  
**Safety:** Use authorized, disposable local labs, synthetic data, no production credentials, no unauthorized availability tests.  
**Status:** Authored Markdown lesson; technical and novice-lab review pending  
**Last tested:** Not yet independently executed with learners, platform-specific behavior must be verified in a supervised lab.

## 1. What you will learn

Write a small local test, explain a least-privilege CI workflow, review dependencies, and record the identity of a test artifact.

## 2. Map of the workflow

~~~mermaid
flowchart LR
  Change[Proposed change] --> CI[Automated tests and reviews]
  CI --> Gate{All required checks pass?}
  Gate -->|No| Fix[Correct code or dependency]
  Fix --> CI
  Gate -->|Yes| Build[Build and identify artifact]
  Build --> Review[Human approval before release]
~~~

**Text alternative:** flowchart LR
  Change[Proposed change]  leads to  CI[Automated tests and reviews]
  CI  leads to  Gate{All required checks pass?}
  Gate  leads to |No| Fix[Correct code or dependency]
  Fix  leads to  CI
  Gate  leads to |Yes| Build[Build and identify artifact]
  Build  leads to  Review[Human approval before release].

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

**Author verification:** Markdown authored; classroom novice testing, tool-version review, and actual lab-run evidence remain open.

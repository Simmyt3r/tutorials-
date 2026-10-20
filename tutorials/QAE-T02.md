# QAE-T02: Playwright: Test a Safe Local Browser Interaction

**Module ID:** QAE-T02  
**Track:** Software QA practical tool labs · Level 4  
**Prerequisites:** [QAE02](QAE02.md), [QAE04](QAE04.md)  
**Practical outcome:** Create an inspectable, privacy-safe QA artifact and demonstrate or plan a valid tool operation.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Live tool and novice classroom execution pending.  
**Tool policy:** Only self-owned or explicitly authorized practice accounts and test projects.

## 1. Familiar testing problem

A report that simply says 'it works' cannot be reproduced. The goal here is a small traceable test, whether in a spreadsheet, a local browser runner, Python or a defect tracker.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Create local demo HTML]-->B[Install test framework]
 B-->C[Write browser assertion]
 C-->D[Run local test]
 D-->E[Inspect trace on failure]
 E-->F[Keep reproducible version]
~~~

**Text alternative:** Begin with a clear requirement, create or operate a small test safely, check actual outcome, record the environment, and report faults without leaking sensitive data.

## 3. New vocabulary

Playwright drives browser interactions; locator finds accessible controls; assertion checks expected state; fixture prepares repeatable environment; headless runs without visible browser window; trace captures diagnostic evidence if configured.

## 4. Step-by-step software lab

1. Use your own disposable local directory only, with Node.js/npm installed and permission to install testing tools. Do not automate logins or tests against an unrelated website.
2. Create a small file index.html with one button and status text. Save this exact minimal practice page, with no user information:
3. 
~~~html
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Practice</title></head>
<body><h1>Practice checklist</h1><button id="start">Start practice</button>
<p id="status">Not started</p>
<script>
document.querySelector('#start').addEventListener('click', () => {
  document.querySelector('#status').textContent = 'Started';
});
</script></body></html>
~~~
4. Initialize a disposable Node project with npm init -y, then install the official Playwright test runner following supported version guidance. Illustrative commands: npm install -D @playwright/test; npx playwright install chromium. Downloads require data and a compatible PC.
5. Start a temporary local server in the same directory, e.g. Python -m http.server 8000 (or py -m http.server 8000 on Windows). Check locally that http://127.0.0.1:8000/index.html serves the page.
6. Create tests/practice.spec.js with one role-based test:
7. 
~~~javascript
const { test, expect } = require('@playwright/test');

test('clicking Start updates the status', async ({ page }) => {
  await page.goto('http://127.0.0.1:8000/index.html');
  await expect(page.getByRole('heading', { name: 'Practice checklist' })).toBeVisible();
  await page.getByRole('button', { name: 'Start practice' }).click();
  await expect(page.getByText('Started', { exact: true })).toBeVisible();
});
~~~
8. With local server still running, execute npx playwright test --project=chromium only if a matching project configuration exists, otherwise npx playwright test. Note tests may default to multiple browsers depending on generated config; simplify runner config if needed.
9. Record actual pass/fail/error, browser version and environment. A mere code listing is NOT RUN. If network error appears, inspect local server first rather than changing test expected result.
10. Introduce deliberate defect by making status change to In progress rather than Started; rerun to see a real FAIL if environment permits, then repair and retest.
11. Explain getByRole uses accessible semantics and reduces brittle dependence on CSS selectors. It does not by itself prove the page fully accessible or mobile-compatible.
12. Stop local server after tests; keep script, HTML, package/lock files and clearly dated evidence. Never include credentials or system-local user info in a public trace.

## 5. Guided exercise with a change

Change button text to Begin and test still expects Start practice. Decide whether the UI or test has the outdated acceptance criterion; update consistently with requirement, not merely to force green.

## 6. Independent practice

Add a second test verifying initial Not started text and a third test for button keyboard activation. Run locally if possible, record versions and correct observed outcomes.

**Submit:** Actual code/spreadsheet/issue reference if created, or explicitly labelled paper simulation; command and output record, test statuses PASS/FAIL/NOT RUN, and privacy/permissions checklist.

## 7. Model answer and expected check

A correctly served local page should change status to Started when clicked; actual Playwright PASS cannot be asserted without running supported browser and local server.

## 8. Troubleshooting

Server connection refused -> launch/check port. Browser missing -> install supported Chromium. Test discovery fails -> filename/config. Selector fails -> inspect semantic label. Production URL used -> stop.

## 9. Five questions and worked answers

What is locator? Find element. Is local server required for page.goto sample? Yes. Does a test definition imply PASS? No. Why getByRole? Accessible meaning. Should tests target production without authorization? No.

## 10. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Tool setup and ethical scope | 5 |
| Guided operations or clear simulation | 5 |
| Independent changed-data attempt | 5 |
| Measurable assertions and evidence | 5 |
| Troubleshooting and reproducibility | 5 |
| Data protection and clear explanation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; paper-only submissions do not certify proficiency with Playwright, pytest or GitHub.

## 11. Offline and accessibility route

Use manual expected/output tables with accessible labels and diagrams described in text. Do not require paid accounts; record unavailable command/browser execution as NOT RUN rather than inventing a screenshot.

## 12. Next tutorial and documentation

**Next:** [QAE-T03](QAE-T03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://playwright.dev/docs/intro

**Author QA:** Tutorial directions are authored; any application-specific success must be observed by the learner or a supervised tester.

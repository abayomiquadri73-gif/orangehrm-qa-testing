# OrangeHRM QA Testing

Manual and automated testing of **OrangeHRM 5.9.1**, an open-source HR management system, using its public demo site.

I planned the testing, wrote and ran test cases, logged defects in Jira, and started an automated regression suite in Python.

## What's in this repo

| Folder / file | Contents |
|---|---|
| `docs/test-plan.md` | Scope, approach, environment, risks and severity levels |
| `docs/test-cases.md` | 39 test cases with steps, expected results and pass/fail status |
| `tests/ui/` | Automated UI tests (pytest + Playwright) |
| `requirements.txt` | Python packages needed to run the tests |

## Results so far

- **39** test cases written: **14** passed, **4** failed, **21** planned for the next round
- **4** defects logged in Jira

| Jira ID | Defect | Severity |
|---|---|---|
| OHQA-6 | Timesheet shows "Successfully Saved" but discards all changes when one row has no hours | High |
| OHQA-7 | Education records cannot be deleted ("Records Not Found") | Medium |
| OHQA-4 | Add Employee accepts a first name made only of symbols | Low |
| OHQA-5 | Leave date error says "after" but the same date is accepted | Trivial |

For OHQA-6 and OHQA-7 I ran comparison tests to isolate the cause. The timesheet only loses data when a row has no hours, and the delete failure affects Education records but not Skills or Work Experience.

## Running the automated tests

```
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell
pip install -r requirements.txt
python -m playwright install chromium
pytest -v
```

## Tools

Jira, Python, pytest, Playwright, Git and GitHub, Chrome on Windows 11.

# Test Plan: OrangeHRM QA Testing

**Author:** Quadri Abayomi
**Version:** 1.0 (December 2026)

## 1. Purpose

This plan describes how I test the OrangeHRM web application: what I test, how I test it, and how I report defects. The goal is to check that core features work as expected and to find and document defects clearly enough for a developer to reproduce and fix them.

## 2. Application under test

| Item | Detail |
|---|---|
| Application | OrangeHRM Open Source |
| Version | 5.9.1 (shown in the page footer) |
| URL | https://opensource-demo.orangehrmlive.com |
| Type | Web-based HR management system |

## 3. Scope

### In scope

- **Authentication:** login, logout, session handling after logout
- **Access control:** what an ESS (employee) user can and cannot reach compared with an Admin
- **PIM:** adding employees, field validation, search, sorting, editing and deleting records
- **Leave:** assigning and applying for leave, date validation, leave balance checks
- **My Info:** file attachments (size and type limits)
- **UI layout:** narrow window and zoom

### Out of scope

- Performance and load testing
- Security testing beyond basic access control and input handling
- Time, Performance, Claim and Buzz modules (may be added in a later round)
- Email notifications
- The OrangeHRM mobile app

## 4. Approach

1. **Exploratory testing:** short, focused sessions on one area at a time, looking for unexpected behaviour.
2. **Manual test cases:** written cases with clear steps and expected results, recorded in `test-cases.md`.
3. **Automated UI tests:** pytest and Playwright cover the main flows as a regression suite.
4. **API tests:** pytest and `requests` check the application's REST endpoints.
5. **Continuous integration:** GitHub Actions runs the automated tests on every push and saves an HTML report.

## 5. Test environment

| Item | Detail |
|---|---|
| Browser | Google Chrome (latest) |
| OS | Windows 11; Ubuntu on WSL2 for automated tests |
| Tools | Jira (defect tracking), GitHub, Python, pytest, Playwright |
| Users | Admin (demo account) and an ESS user created for testing |

## 6. Test data

- Test records use a recognisable prefix such as `QA_` so they are easy to find.
- Names are made unique (for example with a timestamp) so they do not clash with other users' data.

## 7. Entry and exit criteria

**Entry:** the demo site is reachable, the Admin account can log in, and the test cases for the area are written.

**Exit:** all planned test cases for the round have been run, every failure is logged in Jira, and the results are summarised in the test report.

## 8. Defect management

Defects are logged in Jira (project key `OHQA`) and mirrored as GitHub Issues. Each report includes a title, environment, steps to reproduce, expected result, actual result, severity and a screenshot.

| Severity | Meaning |
|---|---|
| Critical | Blocks a core feature or exposes data; no workaround |
| High | Major feature broken or access control fails |
| Medium | Feature works incorrectly, but a workaround exists |
| Low | Minor problem, such as weak validation, with little impact |
| Trivial | Cosmetic or wording issue |

## 9. Risks

| Risk | Mitigation |
|---|---|
| The demo is shared, so other users change or delete data | Create fresh test data for each run and do not rely on existing records |
| The demo resets regularly | Automated tests create their own data and do not depend on earlier runs |
| Other users change settings (for example the date format) | Check settings before date tests and record them in the test notes |
| Demo downtime | Option to run OrangeHRM locally with Docker |

## 10. Deliverables

- Test plan (this document)
- Test cases (`test-cases.md`)
- Defect reports in Jira and GitHub Issues
- Automated UI and API test suites
- HTML test report from CI

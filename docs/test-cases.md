# Test Cases: OrangeHRM QA Testing

**Application:** OrangeHRM OS 5.9.1 (public demo)
**Browser:** Google Chrome on Windows 11
**Status key:** Pass, Fail, Not run

## Summary

| Module | Total | Pass | Fail | Not run |
|---|---|---|---|---|
| Authentication and access | 9 | 5 | 0 | 4 |
| PIM | 15 | 2 | 1 | 12 |
| Leave | 5 | 4 | 0 | 1 |
| Time (timesheets) | 2 | 1 | 1 | 0 |
| Qualifications | 4 | 2 | 2 | 0 |
| My Info | 2 | 0 | 0 | 2 |
| UI layout | 2 | 0 | 0 | 2 |
| **Total** | **39** | **14** | **4** | **21** |

## Defects found

| Jira ID | Summary | Severity |
|---|---|---|
| OHQA-6 | Time: timesheet shows "Successfully Saved" but discards all changes when one row has no hours | High |
| OHQA-7 | Qualifications: Education records cannot be deleted ("Records Not Found") | Medium |
| OHQA-4 | PIM: Add Employee accepts a first name made only of symbols | Low |
| OHQA-5 | Leave: date error says "after" but the same date is accepted | Trivial |

## Authentication and access

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-AUTH-01 | Log in with valid Admin credentials | 1. Open the login page<br>2. Enter valid username and password<br>3. Click Login | Dashboard opens | Not run | |
| TC-AUTH-02 | Log in with a wrong password | 1. Enter valid username, wrong password<br>2. Click Login | "Invalid credentials" message; user stays on login page | Not run | |
| TC-AUTH-03 | Log in with empty fields | 1. Leave both fields empty<br>2. Click Login | "Required" shown under both fields | Not run | |
| TC-AUTH-04 | Username case sensitivity | 1. Enter the username in a different case<br>2. Enter the correct password<br>3. Click Login | Behaviour is consistent and documented | Not run | |
| TC-AUTH-05 | Back button after logout | 1. Log in and open PIM<br>2. Log out<br>3. Press Back, then refresh | Login page shown; no employee data visible | Pass | |
| TC-AUTH-06 | Open a saved page link after logout | 1. Copy the PIM Employee List URL while logged in<br>2. Log out<br>3. Paste the URL | Redirected to login page | Pass | |
| TC-AUTH-07 | ESS user opens Admin page by URL | 1. Log in as an ESS user<br>2. Paste `/web/index.php/admin/viewSystemUsers` | Access denied ("Credential Required") | Pass | |
| TC-AUTH-08 | ESS user opens PIM list by URL | 1. Log in as an ESS user<br>2. Paste `/web/index.php/pim/viewEmployeeList` | Access denied | Pass | |
| TC-AUTH-09 | ESS user menu hides admin modules | 1. Log in as an ESS user<br>2. Check the side menu | Admin and PIM are not shown | Pass | |

## PIM (employee records)

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-PIM-01 | Add employee with valid names | 1. PIM > Add Employee<br>2. Enter first and last name<br>3. Save | Employee saved; profile page opens | Not run | |
| TC-PIM-02 | Save with required fields empty | 1. PIM > Add Employee<br>2. Leave First and Last Name empty<br>3. Save | "Required" shown under each empty field | Not run | |
| TC-PIM-03 | First name longer than 30 characters | 1. Enter a 300-character first name<br>2. Save | "Should not exceed 30 characters"; record not saved | Pass | |
| TC-PIM-04 | First name with only symbols | 1. Enter first name `@#$%`, last name `Test`<br>2. Save | Name rejected with a validation message | Fail | OHQA-4 |
| TC-PIM-05 | HTML tags in a name are shown as text | 1. Add employee named `<b>test</b>`<br>2. Search for it in Employee List | Name shown as plain text, not bold | Pass | |
| TC-PIM-06 | Name with accents and apostrophes | 1. Add employee `José O'Brien`<br>2. Save and search for it | Saved and displayed correctly | Not run | |
| TC-PIM-07 | Duplicate Employee ID | 1. Add employee using an existing Employee ID<br>2. Save | "Employee Id already exists"; not saved | Not run | |
| TC-PIM-08 | Search by partial name | 1. Employee List<br>2. Type part of a name<br>3. Search | Matching employees listed | Not run | |
| TC-PIM-09 | Search is not case sensitive | 1. Search the same name in lower and upper case | Same results both times | Not run | |
| TC-PIM-10 | Records Found matches rows shown | 1. Reset filters<br>2. Note "Records Found"<br>3. Count rows across all pages | Counts match | Not run | |
| TC-PIM-11 | Reset clears all filters | 1. Fill several filters<br>2. Click Reset | All filters cleared; full list shown | Not run | |
| TC-PIM-12 | Sort by Last Name | 1. Click the Last Name sort control<br>2. Choose ascending, then descending | Rows sorted correctly each time | Not run | |
| TC-PIM-13 | Edit an employee | 1. Open an employee<br>2. Change a field<br>3. Save and reopen | Change is saved | Not run | |
| TC-PIM-14 | Delete an employee | 1. Delete a test employee<br>2. Confirm<br>3. Search for it in PIM and Directory | Removed from both | Not run | |
| TC-PIM-15 | Cancel a delete | 1. Click delete on an employee<br>2. Click Cancel | Record is kept | Not run | |

## Leave

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-LV-01 | To Date before From Date | 1. Leave > Assign Leave<br>2. Set To Date earlier than From Date | Validation message; cannot submit | Pass | |
| TC-LV-02 | Same-day leave | 1. Set From and To to the same date<br>2. Assign | One-day leave saved | Pass | OHQA-5 (message wording) |
| TC-LV-03 | Impossible date | 1. Type 30 February in the date field | Date rejected with a message | Pass | |
| TC-LV-04 | Assign leave with zero balance | 1. Pick an employee with 0.00 days<br>2. Fill in dates<br>3. Assign | Warning about insufficient balance before confirming | Pass | |
| TC-LV-05 | Weekend-only leave | 1. Assign leave for a Saturday and Sunday only | Days counted follow the work-week setting | Not run | |

## Time (timesheets)

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-TIME-01 | Save timesheet with hours on every row | 1. Time > My Timesheets > Edit<br>2. Add a row and enter 2 hours on Wednesday<br>3. Save | New row and hours shown in My Timesheet | Pass | |
| TC-TIME-02 | Save timesheet with one empty row | 1. Edit timesheet<br>2. Add a row with 2 hours and another row with no hours<br>3. Save | Rows with hours are saved, or a validation message asks for hours | Fail | OHQA-6 |

## Qualifications

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-QUAL-01 | Delete Education record (Level only) | 1. My Info > Qualifications > Education > Add, Level only<br>2. Save<br>3. Delete it | Record deleted | Fail | OHQA-7 |
| TC-QUAL-02 | Delete Education record (Level, Year, GPA) | 1. Add Education with Year 2023 and GPA 3.5<br>2. Save<br>3. Delete it | Record deleted | Fail | OHQA-7 |
| TC-QUAL-03 | Delete a Skill record | 1. Add a Skill<br>2. Delete it | Record deleted | Pass | |
| TC-QUAL-04 | Delete Work Experience with the row bin icon | 1. Click the bin icon on a Work Experience row<br>2. Confirm | Confirmation shown, then record deleted | Pass | |

## My Info

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-MI-01 | Upload a valid attachment | 1. My Info > Attachments > Add<br>2. Upload a small PDF | File listed in attachments | Not run | |
| TC-MI-02 | Upload a file over the size limit | 1. Upload a file larger than the stated limit | Clear error message; file not saved | Not run | |

## UI layout

| ID | Title | Steps | Expected result | Status | Bug |
|---|---|---|---|---|---|
| TC-UI-01 | Narrow window | 1. Resize the browser to phone width<br>2. Open PIM and Leave | Content readable; no overlapping buttons | Not run | |
| TC-UI-02 | 200% zoom | 1. Zoom the browser to 200%<br>2. Open Employee List | Table and buttons usable | Not run | |

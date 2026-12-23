# Expanded CRM Test Plan

Run automated tests from the project root using `python -m pytest -v`. Record the real result and date after execution. Do not mark a test as passed before running it.

| Test ID | Requirement(s) | Test procedure | Expected result | Test type |
|---|---|---|---|---|
| TC-01 | FR-01, NFR-04 | Log in with valid admin credentials | Dashboard opens | Functional |
| TC-02 | FR-02 | Submit an incorrect password | Clear error is shown; session is not created | Negative |
| TC-03 | FR-03 | Log out and revisit dashboard | Session is cleared; login is required | Security |
| TC-04 | FR-04, NFR-05 | Access admin page as sales user | Access is denied | Authorization |
| TC-05 | FR-05 | Create a user as administrator | New account is stored | Functional |
| TC-06 | FR-06, FR-07, FR-32 | Create customer with mandatory name | Customer is stored with generated ID | Functional |
| TC-07 | FR-08 | Edit an existing customer | Updated values are displayed | Functional — pending feature |
| TC-08 | FR-09 | Delete/archive customer according to role | Record is removed/archived as designed | Functional |
| TC-09 | FR-10 | Create two customers with same configured identifier | Duplicate is rejected | Negative — pending feature |
| TC-10 | FR-11 | Search by name, email and company | Matching records are returned | Functional |
| TC-11 | FR-12, FR-13 | Create lead with contact and source details | Lead is stored | Functional |
| TC-12 | FR-14 | Change lead status through permitted states | New status is persisted | Functional |
| TC-13 | FR-15 | Convert a qualified lead | Customer is created once; lead is marked converted/removed per design | Integration |
| TC-14 | FR-16 | Create and update opportunity value/stage | Opportunity changes are persisted | Functional — pending feature |
| TC-15 | FR-17, FR-18, FR-20 | Record call/email/meeting against customer or lead | Correct interaction is associated and timestamped | Integration |
| TC-16 | FR-19 | Open customer interaction history | Entries appear in chronological order | Functional — pending feature |
| TC-17 | FR-21, FR-22 | Create task linked to a CRM record and user | Task stores due date, priority, assignee and description | Functional |
| TC-18 | FR-23 | Change task Pending → In Progress → Completed | Each status is persisted | Functional |
| TC-19 | FR-24 | Create past-due and future tasks | Upcoming and overdue tasks are distinguished | Functional |
| TC-20 | FR-25 | Configure reminder for upcoming task | Notification is generated at configured time | Functional — optional |
| TC-21 | FR-26–FR-29 | Generate and filter sales/customer report | Correct readable results are displayed | Functional |
| TC-22 | FR-30 | Export report | Valid CSV/PDF file is generated | Functional — optional |
| TC-23 | FR-31, NFR-03, NFR-10, NFR-25 | Create/update/delete linked records | Constraints and transactions preserve consistency | Integrity |
| TC-24 | FR-33, NFR-11, NFR-16 | Submit invalid/missing form data | Helpful validation message appears | Negative |
| TC-25 | FR-34 | Perform a significant data change | Audit event is stored | Audit — pending feature |
| TC-26 | FR-35, NFR-12 | Back up database and restore to test location | Restored records match backup | Recovery |
| TC-27 | NFR-01 | Measure common operations under normal load | Operations complete within 3 seconds | Performance |
| TC-28 | NFR-02 | Run load test with 100 concurrent users | System meets defined response/error thresholds | Load |
| TC-29 | NFR-06 | Access deployed app over HTTP/HTTPS | HTTPS protects network traffic | Security |
| TC-30 | NFR-07, NFR-09, NFR-26 | Test malformed input and unauthorized record access | Input is safely handled; unauthorized access is blocked | Security |
| TC-31 | NFR-13 | Monitor service over a defined month | Availability target is evaluated | Reliability |
| TC-32 | NFR-14–NFR-17 | Conduct usability/accessibility review | Navigation, labels, keyboard access and messages are usable | Usability |
| TC-33 | NFR-18–NFR-20 | Review structure, documentation and style checks | Code is maintainable and documented | Inspection |
| TC-34 | NFR-21, NFR-22 | Increase data volume and resource capacity | System scales without redesign | Scalability |
| TC-35 | NFR-23, NFR-24 | Test supported browsers and deployment environments | App works in target environments | Compatibility |

## Execution summary

- Automated tests currently present in `tests/test_app.py`: 15 test functions.
- The table above is the expanded planned test suite, not evidence that all 35 cases have been executed. The automated test file covers the core implemented workflows; NFR and operational cases still require manual or dedicated test tooling.
- Fill in actual result, status, tester and execution date during testing.

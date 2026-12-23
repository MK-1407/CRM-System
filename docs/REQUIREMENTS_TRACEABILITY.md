# Requirements Traceability Matrix

Status describes the current prototype in this repository, not the desired final system.

Legend: **Implemented** = present in the prototype; **Partial** = only a subset is present; **Not implemented** = no corresponding feature/evidence yet; **Environment-dependent** = requires deployment or operational evidence.

## Functional requirements

| ID | Current status | Evidence / gap |
|---|---|---|
| FR-01 | Implemented | `/login`; password hash verification |
| FR-02 | Implemented | Invalid login displays flash error |
| FR-03 | Partial | `/logout` clears session; production cookie/session hardening remains |
| FR-04 | Partial | Admin-only user management; finer-grained permissions are not implemented |
| FR-05 | Partial | Admin can create and activate/deactivate users; user profile editing and password reset are absent |
| FR-06 | Implemented | Customer creation form and route |
| FR-07 | Partial | Unique internal ID/customer code, address and contact fields exist; broader contact model is limited |
| FR-08 | Implemented | Customer listing and edit route are available |
| FR-09 | Partial | Delete exists; archive and per-role delete policy are missing |
| FR-10 | Partial | Duplicate email/phone and customer-code checks exist; fuzzy name/company deduplication is absent |
| FR-11 | Partial | Search by name, company, email and phone; advanced filters are absent |
| FR-12 | Implemented | Lead creation and listing |
| FR-13 | Partial | Name/email/source/status exist; assigned representative and full contact details are missing |
| FR-14 | Implemented | Lead status can be updated through New, Contacted, Qualified and Lost |
| FR-15 | Partial | Lead conversion creates a customer and moves linked interactions/tasks/opportunities; duplicate email is blocked; qualification enforcement is absent |
| FR-16 | Partial | Opportunity creation and stage updates exist; editing all deal fields and advanced forecasting are absent |
| FR-17 | Partial | Customer/lead interaction notes can be logged; full type selection, editing and deletion are absent |
| FR-18 | Implemented | Interactions can be linked to either a customer or a lead |
| FR-19 | Implemented | Central interaction history page lists customer and lead interactions |
| FR-20 | Partial | Timestamp, type, notes and logging user are stored; richer interaction entry/editing is absent |
| FR-21 | Implemented | Tasks can be linked to customers or leads |
| FR-22 | Partial | Tasks support title, due date, priority and assignee; description field is absent |
| FR-23 | Implemented | Pending, In Progress and Completed states are supported |
| FR-24 | Partial | Overdue tasks are flagged and counted; dedicated upcoming-task filtering is absent |
| FR-25 | Not implemented | Notifications/reminders are absent |
| FR-26 | Partial | Dashboard and report summary include customer, lead, won-deal, pipeline and overdue-task metrics; advanced reports are absent |
| FR-27 | Partial | Dashboard summary is visible to authenticated roles; permission-specific sales summary is absent |
| FR-28 | Not implemented | Report filters are absent |
| FR-29 | Partial | Dashboard metrics are readable; report presentation is not implemented |
| FR-30 | Partial | Customer CSV export exists; PDF export and report-specific exports are absent |
| FR-31 | Implemented | SQLite stores users, customers, leads, tasks, interactions, opportunities and audit events |
| FR-32 | Partial | Basic required-field checks exist; comprehensive server-side validation is needed |
| FR-33 | Partial | Flash messages cover selected errors; consistent error handling is incomplete |
| FR-34 | Partial | Selected create/update/delete/convert actions are recorded; audit coverage is not exhaustive |
| FR-35 | Partial | Admin can download an SQLite online backup; scheduled backups and a tested restore workflow are absent |

## Non-functional requirements

| ID | Current status | Evidence / gap |
|---|---|---|
| NFR-01 | Not verified | No measured response-time test |
| NFR-02 | Not verified | No 100-user load test or production deployment |
| NFR-03 | Partial | SQLite transactions and foreign-key enforcement; broader integrity tests needed |
| NFR-04 | Implemented | Protected routes use login guard |
| NFR-05 | Partial | Admin guard exists; role matrix is limited |
| NFR-06 | Environment-dependent | HTTPS must be configured at deployment/reverse-proxy layer |
| NFR-07 | Partial | Parameterized SQL and basic form validation; security testing remains |
| NFR-08 | Implemented | Werkzeug password hashing |
| NFR-09 | Partial | Login and admin route protection; full data-level authorization review needed |
| NFR-10 | Partial | SQLite transactions/foreign key; comprehensive consistency tests needed |
| NFR-11 | Partial | Flash messages exist; error handling needs broader coverage |
| NFR-12 | Not implemented | No backup recovery evidence |
| NFR-13 | Not verified | Availability depends on hosting and monitoring |
| NFR-14 | Partial | Shared navigation template and consistent Bootstrap layout |
| NFR-15 | Not verified | Requires usability evaluation with representative users |
| NFR-16 | Partial | Basic required-field and login messages |
| NFR-17 | Not verified | Accessibility audit not performed |
| NFR-18 | Partial | Flask routes/templates/tests separated; application logic remains concentrated in one module |
| NFR-19 | Partial | README and test plan exist; deployment and design docs need expansion |
| NFR-20 | Partial | Basic consistent naming/style; linting/formatting not configured |
| NFR-21 | Not verified | No scaling/deployment test |
| NFR-22 | Not verified | No growth/load test |
| NFR-23 | Not verified | Cross-browser test matrix not executed |
| NFR-24 | Not verified | Deployment portability not tested |
| NFR-25 | Partial | Required fields, primary keys and foreign key; duplicate and domain constraints incomplete |
| NFR-26 | Partial | Authentication and admin restriction exist; comprehensive authorization matrix needed |

## Important viva statement

The expanded prototype implements more CRM workflows, but several requirements remain partial or unverified. In particular, notifications, PDF export, scheduled backup/restore, HTTPS deployment, security hardening, accessibility, cross-browser verification, load testing and uptime evidence are not complete. Do not claim these as completed.

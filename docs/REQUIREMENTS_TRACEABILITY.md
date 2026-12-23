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
| FR-05 | Partial | Admin can create users; update/deactivate operations are missing |
| FR-06 | Implemented | Customer creation form and route |
| FR-07 | Partial | SQLite primary key is unique; address field and full contact model are missing |
| FR-08 | Partial | Customer listing exists; update operation is missing |
| FR-09 | Partial | Delete exists; archive and per-role delete policy are missing |
| FR-10 | Not implemented | No duplicate-detection constraint or configured matching rule |
| FR-11 | Partial | Search by name/company; email and additional filters are missing |
| FR-12 | Implemented | Lead creation and listing |
| FR-13 | Partial | Name/email/source/status exist; assigned representative and full contact details are missing |
| FR-14 | Partial | Status can be selected at creation; status-edit workflow is missing |
| FR-15 | Partial | Lead conversion exists; duplicate prevention and qualification enforcement are missing |
| FR-16 | Not implemented | Sales opportunity module is absent |
| FR-17 | Partial | A call interaction can be logged; full interaction types/editing are missing |
| FR-18 | Partial | Interaction has a customer foreign key; lead association is absent |
| FR-19 | Not implemented | Interaction history view is absent |
| FR-20 | Partial | Timestamp and type are stored; complete interaction entry UI is absent |
| FR-21 | Partial | Tasks exist but are not linked to CRM records |
| FR-22 | Partial | Title, due date and priority exist; assigned user and description fields are missing |
| FR-23 | Partial | Completion is supported; In Progress state is missing |
| FR-24 | Not implemented | Upcoming/overdue task views are absent |
| FR-25 | Not implemented | Notifications/reminders are absent |
| FR-26 | Partial | Dashboard counts exist; detailed reports are absent |
| FR-27 | Partial | Dashboard summary is visible to authenticated roles; permission-specific sales summary is absent |
| FR-28 | Not implemented | Report filters are absent |
| FR-29 | Partial | Dashboard metrics are readable; report presentation is not implemented |
| FR-30 | Not implemented | CSV/PDF export is absent |
| FR-31 | Partial | Users, customers, leads, tasks and interactions are stored; sales opportunities are absent |
| FR-32 | Partial | Basic required-field checks exist; comprehensive server-side validation is needed |
| FR-33 | Partial | Flash messages cover selected errors; consistent error handling is incomplete |
| FR-34 | Not implemented | No audit-log table or audit event workflow |
| FR-35 | Not implemented | No backup/restore procedure is included |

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

The prototype demonstrates a subset of the SRS. Requirements marked Partial, Not implemented, or Not verified must not be claimed as completed. They can be explained as limitations and future work.

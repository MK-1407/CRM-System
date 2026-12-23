# Implementation status after CRM feature expansion

## Implemented in the application

- Authentication: login/logout, Werkzeug password hashing, admin/sales roles, inactive-account login block.
- Users: administrator creates accounts and activates/deactivates other users; self-deactivation is blocked.
- Customers: create/list/search/update/delete; customer code and address; duplicate email/phone checks and unique customer code.
- Leads: create/list, status update (New, Contacted, Qualified, Lost), interaction logging, conversion to customer; duplicate-email conversion guard.
- Opportunities: create with amount and expected close date; stages Prospecting, Proposal, Negotiation, Won and Lost.
- Interactions: customer and lead call/note records, user attribution, central history page.
- Tasks: create, assign to active users, link to customer or lead, set due date/priority, update status, overdue indicator.
- Reports: dashboard counters, pipeline summary, won deals, overdue task count; customer CSV export.
- Audit: records selected create/update/delete/convert actions; administrator-only audit page.
- Backup: administrator can download a SQLite backup generated with SQLite's backup API.

## Not implemented / not demonstrated

- Notifications/reminders delivered by email, SMS, browser or push.
- PDF export and report date/owner filters.
- Scheduled backups, automated restore workflow, off-site backup retention and disaster-recovery exercise.
- HTTPS/TLS deployment configuration and production secret management.
- CSRF protection, rate limiting, password reset, session timeout and detailed field-level permissions.
- Proof of 100 concurrent users, 99% uptime, cross-browser compatibility, accessibility audit or <=3-second performance under load.
- Automated recovery verification and full audit coverage for every database mutation.

## Database note

The application creates tables at startup and adds missing columns to support the earlier prototype database. For a clean demonstration, stop the app and optionally remove `crm.db` before first launch if you do not need its existing sample records. Do not delete a database containing data you need.

## Test execution note

The test suite covers the implemented flows. Run `python -m pytest -v` in an environment where `requirements.txt` has been installed. Do not mark any test as passed until it has actually run successfully on the target machine.

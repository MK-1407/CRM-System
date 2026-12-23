# CRM System

A small Customer Relationship Management application built with Python, Flask and SQLite.

## Features
- Login/logout with hashed passwords, administrator/sales roles and account deactivation
- Customer create, read, update and delete; customer IDs, address fields, search and duplicate checks
- Lead management, status updates, interaction logging and lead-to-customer conversion
- Sales opportunities with estimated value and pipeline stages
- Interaction history for customers and leads
- Follow-up tasks with assignee, customer/lead links, priority, status and overdue indicator
- Dashboard and summary reports; customer CSV export
- Administrator audit log and SQLite database backup download
- SQLite persistence and automated pytest test suite


## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Demo account
- Username: `admin`
- Password: `admin123`

Change the demo password and `SECRET_KEY` before any real deployment. This is an academic MVP, not a production-ready CRM. Notifications, PDF export, automated backup scheduling/restore, HTTPS deployment, and formal load/availability testing are not implemented. Configure a strong SECRET_KEY and change the demo password before deployment.

## Tests
Run `python -m pytest -v`. See `TEST_CASES.md` for automated scenarios and remaining manual/non-functional checks.

## Structure
- `app.py`: routes, SQLite schema, authentication and application logic
- `templates/`: Jinja HTML templates
- `tests/test_app.py`: automated functional tests

## Expanded SRS and testing documentation

- `docs/SRS_REQUIREMENTS.md`: complete functional and non-functional requirement baseline.
- `docs/REQUIREMENTS_TRACEABILITY.md`: honest implementation status and evidence for each requirement.
- `TEST_CASES.md`: expanded test plan mapped to requirements. Execute tests before recording pass/fail results.
- `docs/DEVELOPMENT_WORKFLOW.md`: branching and merge workflow.

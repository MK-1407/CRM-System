# CRM System

A small Customer Relationship Management application built with Python, Flask and SQLite.

## Features
- Login/logout with administrator and sales roles
- Customer creation, listing, searching and deletion
- Lead tracking and lead-to-customer conversion
- Follow-up task creation and completion
- Customer interaction logging
- Dashboard summary and administrator user creation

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

Change the demo password and `SECRET_KEY` before any real deployment. This is an academic MVP, not a production-ready CRM.

## Tests
Run `pytest -v`. See `TEST_CASES.md` for the test scenarios and known manual checks.

## Structure
- `app.py`: routes, SQLite schema, authentication and application logic
- `templates/`: Jinja HTML templates
- `tests/test_app.py`: automated functional tests

## Expanded SRS and testing documentation

- `docs/SRS_REQUIREMENTS.md`: complete functional and non-functional requirement baseline.
- `docs/REQUIREMENTS_TRACEABILITY.md`: honest implementation status and evidence for each requirement.
- `TEST_CASES.md`: expanded test plan mapped to requirements. Execute tests before recording pass/fail results.
- `docs/DEVELOPMENT_WORKFLOW.md`: branching and merge workflow.

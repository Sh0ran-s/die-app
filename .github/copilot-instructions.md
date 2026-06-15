# Copilot Instructions — Diet Manager

This is a Django 5.2 project for meal and nutrition tracking.

## Project Context
- **Server**: Runs on port 8001 (`python manage.py runserver 8001`)
- **Database**: SQLite (`db.sqlite3`)
- **Jira Integration**: Connects to jira-tracker at `http://localhost:8000` via REST API using Token auth

## Conventions
- Follow Django best practices and PEP 8
- Use Django's class-based views for API endpoints (DRF)
- Use function-based views with `@login_required` for web pages
- Templates extend `base.html`
- Keep URL patterns in `dietmanager/urls.py` (web) and `dietmanager/api_urls.py` (API)

## Jira Solver Agent
Use the `@jira-solver` agent to fetch and solve tickets from the jira-tracker project. It can be invoked with a ticket ID like `JIRA-5`.

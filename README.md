# Diet Manager

A Django-based meal & nutrition tracker with built-in Jira Tracker integration.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8001   # runs on port 8001
```

## Jira Tracker Integration

This app connects to a separate **jira-tracker** instance via REST API to fetch and solve tickets related to the dietmanager project.

### How it works

```
┌─────────────────────┐         REST API          ┌─────────────────────┐
│   Diet Manager      │ ◄──────────────────────── │   Jira Tracker      │
│   (port 8001)       │  GET /api/ticket/JIRA-1/  │   (port 8000)       │
│                     │  PATCH .../update_status/  │                     │
│   dietmanager/      │ ────────────────────────► │   tickets/          │
│   jira_client/      │                           │   api_urls.py       │
│     client.py       │                           │   api_views.py      │
│     solver.py       │                           │                     │
└─────────────────────┘                           └─────────────────────┘
```

### Setup Integration

1. Start **jira-tracker** on port 8000:
   ```bash
   cd ../jira-tracker
   python manage.py runserver 8000
   ```

2. Create an API token in jira-tracker:
   ```bash
   cd ../jira-tracker
   python manage.py drf_create_token <your-username>
   ```

3. Add the token to `dietmanager_project/settings.py`:
   ```python
   JIRA_TRACKER_BASE_URL = 'http://localhost:8000'
   JIRA_TRACKER_API_TOKEN = '<your-token-here>'
   ```

4. Start **dietmanager** on port 8001:
   ```bash
   python manage.py runserver 8001
   ```

5. Visit **http://localhost:8001/agent/** to fetch and solve jira-tracker tickets.

### Jira Tracker API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/tickets/` | GET | List all tickets (filterable by `project`, `type`, `status`) |
| `/api/ticket/JIRA-1/` | GET | Get a single ticket by ID |
| `/api/tickets/JIRA-1/update_status/` | PATCH | Update ticket status |

### Copilot Agent (VS Code)

For VS Code Copilot integration, a custom `jira-solver` agent is available in the jira-tracker workspace. The dietmanager repo uses the `jira_client` module to communicate with jira-tracker's REST API — no MCP server or Atlassian integration needed.

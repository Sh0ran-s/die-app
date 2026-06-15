"""
Client to communicate with jira-tracker's REST API.

jira-tracker runs on a separate server (default: http://localhost:8000).
This client uses Token Authentication to fetch and update tickets.
"""

import requests
from django.conf import settings


# Configure these in dietmanager_project/settings.py
JIRA_TRACKER_BASE_URL = getattr(settings, 'JIRA_TRACKER_BASE_URL', 'http://localhost:8000')
JIRA_TRACKER_API_TOKEN = getattr(settings, 'JIRA_TRACKER_API_TOKEN', '')


class JiraTrackerClient:
    """HTTP client for jira-tracker REST API."""

    def __init__(self, base_url=None, token=None):
        self.base_url = (base_url or JIRA_TRACKER_BASE_URL).rstrip('/')
        self.token = token or JIRA_TRACKER_API_TOKEN
        self.session = requests.Session()
        if self.token:
            self.session.headers['Authorization'] = f'Token {self.token}'

    def list_tickets(self, project=None, status=None, ticket_type=None):
        """List all tickets, optionally filtered."""
        params = {}
        if project:
            params['project'] = project
        if status:
            params['status'] = status
        if ticket_type:
            params['type'] = ticket_type
        resp = self.session.get(f'{self.base_url}/api/tickets/', params=params)
        resp.raise_for_status()
        return resp.json()

    def get_ticket(self, ticket_id):
        """Fetch a single ticket by JIRA-xxx ID."""
        resp = self.session.get(f'{self.base_url}/api/ticket/{ticket_id}/')
        resp.raise_for_status()
        return resp.json()

    def update_ticket_status(self, ticket_id, new_status):
        """Update a ticket's status (todo, in_progress, testing, in_review, done)."""
        resp = self.session.patch(
            f'{self.base_url}/api/tickets/{ticket_id}/update_status/',
            json={'status': new_status},
        )
        resp.raise_for_status()
        return resp.json()

    def search_tickets(self, query):
        """Search tickets by keyword in title."""
        return self.list_tickets(project=query)

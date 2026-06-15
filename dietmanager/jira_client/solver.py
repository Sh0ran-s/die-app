"""
Ticket Solver — fetches ticket details from jira-tracker and applies changes
to the dietmanager codebase.

This is the custom agent that:
1. Fetches ticket details from jira-tracker REST API
2. Analyzes what needs to be done (e.g. "change the colour of the dietmanager app")
3. Returns instructions or directly applies the fix
"""

from .client import JiraTrackerClient


class TicketSolver:
    """Fetch a ticket from jira-tracker and produce a solution plan."""

    def __init__(self, client=None):
        self.client = client or JiraTrackerClient()

    def fetch_and_analyze(self, ticket_id):
        """
        Fetch a ticket and return a structured analysis.

        Returns dict with:
            - ticket: raw ticket data
            - analysis: what needs to be done
            - files_to_change: list of likely files affected
            - status: 'ready' | 'error'
        """
        try:
            ticket = self.client.get_ticket(ticket_id)
        except Exception as e:
            return {
                'ticket': None,
                'analysis': f'Failed to fetch ticket: {e}',
                'files_to_change': [],
                'status': 'error',
            }

        analysis = self._analyze_ticket(ticket)
        return {
            'ticket': ticket,
            'analysis': analysis['summary'],
            'files_to_change': analysis['files'],
            'status': 'ready',
        }

    def solve(self, ticket_id):
        """
        Fetch ticket, analyze, and mark as in_progress.

        Returns the analysis result and updates ticket status.
        """
        result = self.fetch_and_analyze(ticket_id)
        if result['status'] == 'ready':
            try:
                self.client.update_ticket_status(ticket_id, 'in_progress')
                result['ticket_status_updated'] = True
            except Exception:
                result['ticket_status_updated'] = False
        return result

    def mark_done(self, ticket_id):
        """Mark a ticket as done after the fix has been applied."""
        try:
            return self.client.update_ticket_status(ticket_id, 'done')
        except Exception as e:
            return {'error': str(e)}

    def _analyze_ticket(self, ticket):
        """
        Analyze ticket title/description to determine what files
        in the dietmanager project might need changes.
        """
        title = (ticket.get('title') or '').lower()
        desc = (ticket.get('description') or '').lower()
        text = f'{title} {desc}'

        files = []
        summary_parts = []

        # UI/styling changes
        if any(kw in text for kw in ['colour', 'color', 'style', 'css', 'theme', 'background', 'font']):
            files.append('templates/base.html')
            files.append('dietmanager/templates/dietmanager/dashboard.html')
            summary_parts.append('UI/styling change detected')

        # Model changes
        if any(kw in text for kw in ['model', 'field', 'database', 'migration', 'add column']):
            files.append('dietmanager/models.py')
            summary_parts.append('Model/database change detected')

        # Form changes
        if any(kw in text for kw in ['form', 'input', 'validation', 'widget']):
            files.append('dietmanager/forms.py')
            summary_parts.append('Form change detected')

        # View/logic changes
        if any(kw in text for kw in ['view', 'logic', 'endpoint', 'api', 'route', 'url']):
            files.append('dietmanager/views.py')
            files.append('dietmanager/urls.py')
            summary_parts.append('View/routing change detected')

        # Template changes
        if any(kw in text for kw in ['template', 'html', 'page', 'layout', 'button', 'text']):
            files.append('dietmanager/templates/')
            summary_parts.append('Template change detected')

        if not summary_parts:
            summary_parts.append('General change — manual review needed')

        ticket_type = ticket.get('type_display', ticket.get('ticket_type', 'unknown'))
        priority = ticket.get('priority_display', ticket.get('priority', 'unknown'))

        summary = (
            f"[{ticket.get('ticket_id')}] {ticket.get('title')}\n"
            f"Type: {ticket_type} | Priority: {priority}\n"
            f"Analysis: {'; '.join(summary_parts)}"
        )

        return {'summary': summary, 'files': files}

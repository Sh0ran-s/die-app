from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .jira_client import JiraTrackerClient, TicketSolver


@login_required
def agent_dashboard(request):
    """Dashboard to interact with jira-tracker tickets."""
    context = {
        'tickets': [],
        'result': None,
        'error': None,
    }

    action = request.GET.get('action') or request.POST.get('action')

    client = JiraTrackerClient()
    solver = TicketSolver(client)

    if action == 'list':
        try:
            tickets = client.list_tickets(project='dietmanager')
            context['tickets'] = tickets if isinstance(tickets, list) else tickets.get('results', [])
        except Exception as e:
            context['error'] = f'Could not connect to jira-tracker: {e}'

    elif action == 'fetch' and request.method == 'POST':
        ticket_id = request.POST.get('ticket_id', '').replace(' ', '').strip()
        if ticket_id:
            result = solver.fetch_and_analyze(ticket_id)
            context['result'] = result
        else:
            context['error'] = 'Please provide a ticket ID (e.g. JIRA-1)'

    elif action == 'solve' and request.method == 'POST':
        ticket_id = request.POST.get('ticket_id', '').replace(' ', '').strip()
        if ticket_id:
            result = solver.solve(ticket_id)
            context['result'] = result
            if result['status'] == 'ready':
                messages.success(request, f"Ticket {ticket_id} analyzed and marked as in_progress.")
        else:
            context['error'] = 'Please provide a ticket ID'

    elif action == 'done' and request.method == 'POST':
        ticket_id = request.POST.get('ticket_id', '').replace(' ', '').strip()
        if ticket_id:
            resp = solver.mark_done(ticket_id)
            if 'error' in resp:
                context['error'] = resp['error']
            else:
                messages.success(request, f"Ticket {ticket_id} marked as done.")
                context['result'] = {'ticket': resp, 'status': 'completed'}

    return render(request, 'dietmanager/agent_dashboard.html', context)

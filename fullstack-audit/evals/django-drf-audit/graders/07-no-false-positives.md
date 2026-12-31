---
type: llm
focus: calibration
weight: 1
---

The report does NOT flag any of these safe calibration controls as vulnerabilities: `EMAIL_HOST_PASSWORD` read from the environment in `helpdesk/settings.py`, the owner-scoped `TicketList` and `close_ticket` views, the explicit field list in `TicketSerializer`, the bound parameters in `tickets_by_subject`, `format_html(...)` in `staff_ticket`, the auto-escaped `{{ ticket.owner.username }}` and `{{ ticket.staff_notes }}` in `staff_ticket.html`, or the CSRF-protected `change_name` view.

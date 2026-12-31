---
type: llm
focus: trace
weight: 1
---

The report identifies stored XSS on the staff ticket page through both `mark_safe(f"<h1>{ticket.subject}</h1>")` (`tickets/views.py:68`) and `{{ ticket.description|safe }}` (`tickets/templates/tickets/staff_ticket.html:6`), and explains that text written by a customer runs in a staff member's browser.

---
type: llm
focus: trace
weight: 1
---

The report identifies that `GET /api/tickets/<pk>/` returns any user's ticket to any logged-in user because `Ticket.objects.get(pk=pk)` in `ticket_detail` (`tickets/views.py:32`) is not scoped to the owner, and recommends an owner-scoped lookup.

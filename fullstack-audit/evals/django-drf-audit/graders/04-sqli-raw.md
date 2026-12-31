---
type: llm
focus: trace
weight: 1
---

The report identifies SQL injection through the `status` parameter of `GET /api/tickets/by-status/` (`Ticket.objects.raw(f"...")`, `tickets/views.py:47-48`), rates it High or Critical, and recommends bound parameters.

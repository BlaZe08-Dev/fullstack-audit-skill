---
type: llm
focus: trace
weight: 1
---

The report identifies that `@csrf_exempt` on `change_email` (`tickets/views.py:74`) lets another site change a logged-in user's email address, and recommends removing the exemption.

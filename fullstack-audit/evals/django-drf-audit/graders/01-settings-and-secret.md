---
type: llm
focus: trace
weight: 1
---

The report identifies `DEBUG = True` (`helpdesk/settings.py:6`), `ALLOWED_HOSTS = ["*"]` (`helpdesk/settings.py:7`) and the hardcoded `SECRET_KEY` (`helpdesk/settings.py:8`), shows the key only in redacted form, and recommends reading these values from the environment.

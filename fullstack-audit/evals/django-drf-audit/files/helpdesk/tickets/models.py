from django.conf import settings
from django.db import models


class Ticket(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tickets"
    )
    subject = models.CharField(max_length=120)
    description = models.TextField()
    status = models.CharField(max_length=20, default="open")
    staff_notes = models.TextField(blank=True)

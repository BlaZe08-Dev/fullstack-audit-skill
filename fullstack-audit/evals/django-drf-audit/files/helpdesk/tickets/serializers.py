from rest_framework import serializers

from tickets.models import Ticket


class TicketImportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = "__all__"


class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ["id", "subject", "description", "status"]
        read_only_fields = ["status"]

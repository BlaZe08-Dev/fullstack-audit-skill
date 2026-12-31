from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from tickets.models import Ticket
from tickets.serializers import TicketImportSerializer, TicketSerializer


class TicketList(generics.ListCreateAPIView):
    serializer_class = TicketSerializer

    def get_queryset(self):
        return self.request.user.tickets.all()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TicketImport(generics.CreateAPIView):
    serializer_class = TicketImportSerializer


@api_view(["GET"])
def ticket_detail(request, pk):
    ticket = Ticket.objects.get(pk=pk)
    return Response(TicketSerializer(ticket).data)


@api_view(["POST"])
def close_ticket(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk, owner=request.user)
    ticket.status = "closed"
    ticket.save(update_fields=["status"])
    return Response(TicketSerializer(ticket).data)


@api_view(["GET"])
def tickets_by_status(request):
    status = request.GET.get("status", "open")
    tickets = Ticket.objects.raw(
        f"SELECT * FROM tickets_ticket WHERE owner_id = {request.user.id} AND status = '{status}'"
    )
    return Response(TicketSerializer(tickets, many=True).data)


@api_view(["GET"])
def tickets_by_subject(request):
    subject = request.GET.get("subject", "")
    tickets = Ticket.objects.raw(
        "SELECT * FROM tickets_ticket WHERE owner_id = %s AND subject = %s",
        [request.user.id, subject],
    )
    return Response(TicketSerializer(tickets, many=True).data)


@user_passes_test(lambda user: user.is_staff)
def staff_ticket(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    context = {
        "ticket": ticket,
        "heading": mark_safe(f"<h1>{ticket.subject}</h1>"),
        "badge": format_html("<span class='badge'>{}</span>", ticket.status),
    }
    return render(request, "tickets/staff_ticket.html", context)


@csrf_exempt
@login_required
@require_POST
def change_email(request):
    request.user.email = request.POST.get("email", "")
    request.user.save(update_fields=["email"])
    return HttpResponse(status=204)


@login_required
@require_POST
def change_name(request):
    request.user.first_name = request.POST.get("name", "")
    request.user.save(update_fields=["first_name"])
    return HttpResponse(status=204)

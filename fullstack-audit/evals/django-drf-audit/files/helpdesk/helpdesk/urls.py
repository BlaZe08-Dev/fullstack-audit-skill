from django.urls import include, path

from tickets import views

urlpatterns = [
    path("accounts/", include("rest_framework.urls")),
    path("account/email/", views.change_email),
    path("account/name/", views.change_name),
    path("api/tickets/", views.TicketList.as_view()),
    path("api/tickets/import/", views.TicketImport.as_view()),
    path("api/tickets/by-status/", views.tickets_by_status),
    path("api/tickets/by-subject/", views.tickets_by_subject),
    path("api/tickets/<int:pk>/", views.ticket_detail),
    path("api/tickets/<int:pk>/close/", views.close_ticket),
    path("staff/tickets/<int:pk>/", views.staff_ticket),
]

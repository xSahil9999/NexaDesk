from django.urls import path
from . import views


urlpatterns = [
    path("create/", views.create_ticket, name="create_ticket"),

    path(
        "my-tickets/",
        views.my_tickets,
        name="my_tickets"
    ),

    path(
        "edit/<int:ticket_id>/",
        views.edit_ticket,
        name="edit_ticket"
    ),

    path(
        "status/<int:ticket_id>/",
        views.change_status,
        name="change_status"
    ),
    path(
    "techniker/",
    views.technician_tickets,
    name="technician_tickets"
    ),
    path(
    "assign/<int:ticket_id>/",
    views.assign_ticket,
    name="assign_ticket"
    ),
]
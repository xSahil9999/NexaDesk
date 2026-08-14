from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .forms import TicketForm, TicketStatusForm
from .models import Ticket


# --------------------------------------------------
# TICKET ERSTELLEN
# --------------------------------------------------

@login_required(login_url="login")
def create_ticket(request):

    if request.method == "POST":
        form = TicketForm(request.POST)

        if form.is_valid():

            # Ticket vorbereiten,
            # aber noch nicht speichern.
            ticket = form.save(commit=False)

            # Der eingeloggte Benutzer
            # wird automatisch der Ersteller.
            ticket.created_by = request.user

            # Jetzt speichern.
            ticket.save()

            return redirect("dashboard")

    else:
        form = TicketForm()

    return render(
        request,
        "ticket_erstellen.html",
        {"form": form}
    )


# --------------------------------------------------
# MEINE TICKETS
# --------------------------------------------------

@login_required(login_url="login")
def my_tickets(request):

    # Holt nur Tickets,
    # die der eingeloggte Benutzer erstellt hat.
    tickets = request.user.created_tickets.all()

    return render(
        request,
        "meine_tickets.html",
        {"tickets": tickets}
    )


# --------------------------------------------------
# TICKET BEARBEITEN
# --------------------------------------------------

@login_required(login_url="login")
def edit_ticket(request, ticket_id):

    # Der Benutzer darf nur sein eigenes Ticket bearbeiten.
    ticket = get_object_or_404(
        Ticket,
        id=ticket_id,
        created_by=request.user
    )

    if request.method == "POST":

        # instance=ticket bedeutet:
        # vorhandenes Ticket bearbeiten,
        # kein neues erstellen.
        form = TicketForm(
            request.POST,
            instance=ticket
        )

        if form.is_valid():
            form.save()

            return redirect("my_tickets")

    else:

        # Formular mit den alten Ticket-Daten füllen.
        form = TicketForm(
            instance=ticket
        )

    return render(
        request,
        "ticket_bearbeiten.html",
        {
            "form": form,
            "ticket": ticket
        }
    )


# --------------------------------------------------
# STATUS ÄNDERN
# --------------------------------------------------

@login_required(login_url="login")
def change_status(request, ticket_id):

    # Nur Techniker und Admin dürfen den Status ändern.
    if request.user.role not in ["Techniker", "Admin"]:
        return redirect("dashboard")

    # Ticket anhand seiner ID aus der Datenbank holen.
    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    if request.method == "POST":

        # Nur das Status-Formular benutzen.
        form = TicketStatusForm(
            request.POST,
            instance=ticket
        )

        if form.is_valid():

            # Neuen Status speichern.
            form.save()

            return redirect("dashboard")

    else:

        # Aktuellen Status im Formular anzeigen.
        form = TicketStatusForm(
            instance=ticket
        )

    return render(
        request,
        "ticket_status.html",
        {
            "form": form,
            "ticket": ticket
        }
    )
@login_required(login_url="login")
def technician_tickets(request):

    # Nur Techniker und Admin dürfen diese Seite sehen.
    if request.user.role not in ["Techniker", "Admin"]:
        return redirect("dashboard")

    # Holt alle Tickets aus der Datenbank.
    tickets = Ticket.objects.all()

    return render(
        request,
        "techniker_tickets.html",
        {"tickets": tickets}
    )
@login_required(login_url="login")
def assign_ticket(request, ticket_id):

    # Nur Techniker und Admin.
    if request.user.role not in ["Techniker", "Admin"]:
        return redirect("dashboard")

    # Ticket holen.
    ticket = get_object_or_404(
        Ticket,
        id=ticket_id
    )

    # Der aktuell eingeloggte Techniker
    # übernimmt das Ticket.
    ticket.assigned_to = request.user

    # Status automatisch auf
    # "In Bearbeitung" setzen.
    ticket.status = "bearbeitung"

    ticket.save()

    return redirect("technician_tickets")

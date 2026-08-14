from django.forms import ModelForm
from .models import Ticket


# Formular zum Erstellen und Bearbeiten eines Tickets
class TicketForm(ModelForm):
    class Meta:
        model = Ticket
        fields = ["title", "description", "priority"]


# Extra Formular nur für den Status
# Dieses benutzen später Techniker und Admin.
class TicketStatusForm(ModelForm):
    class Meta:
        model = Ticket
        fields = ["status"]
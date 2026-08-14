from django.contrib.auth.forms import UserCreationForm

# Holt unser eigenes User-Modell aus models.py,
# damit das Registrierungsformular genau mit unserem User arbeitet.
from .models import User


# Eigene Registrierungs-Klasse für NexaDesk.
# Sie erbt von Djangos UserCreationForm und übernimmt dadurch
# die fertige Registrierungslogik, z. B. Passwort und Passwort-Bestätigung.
class RegisterForm(UserCreationForm):

    # Meta enthält Einstellungen für dieses Formular.
    # UserCreationForm.Meta bedeutet:
    # Wir übernehmen zusätzlich die vorhandenen Django-Einstellungen.
    class Meta(UserCreationForm.Meta):

        # Verbindet das Formular mit unserem eigenen User-Modell.
        # Dadurch weiß Django, welchen Benutzer es beim Registrieren erstellen soll.
        model = User

        # Diese Felder sollen bei der Registrierung zusätzlich angezeigt werden.
        # Die Passwortfelder kommen schon automatisch von UserCreationForm.
        fields = ("username", "email")
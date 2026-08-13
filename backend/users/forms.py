from django.contrib.auth.forms import UserCreationForm
from .models import User


# Holt Djangos fertige Klasse für die Benutzer-Registrierung.
# Sie enthält bereits wichtige Funktionen für Benutzername und Passwort.
# Unsere eigene RegisterForm erbt diese Funktionen.
class RegisterForm(UserCreationForm):
    pass
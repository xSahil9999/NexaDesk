from django.contrib.auth.forms import UserCreationForm

# Holt unser eigenes User-Modell aus models.py,
# damit das Registrierungsformular genau mit unserem User arbeitet.
from .models import User


# Eigene Registrierungs-Klasse für NexaDesk.
# Sie erbt von Djangos UserCreationForm und übernimmt dadurch
# die fertige Registrierungslogik, z. B. Passwort und Passwort-Bestätigung.
class RegisterForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "role")
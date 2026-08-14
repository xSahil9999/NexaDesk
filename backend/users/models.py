from django.db import models
from django.contrib.auth.models import AbstractUser


# Unser eigenes Benutzer-Modell.
# Es übernimmt alle Funktionen von Djangos AbstractUser
# und erweitert sie um eine Rolle.
class User(AbstractUser):

    ROLE_CHOICES = [
        ("Mitarbeiter", "Mitarbeiter"),
        ("Techniker", "Techniker"),
        ("Admin", "Admin"),
    ]

    role = models.CharField(
        max_length=20, 
        choices=ROLE_CHOICES,
        default = "Mitarbeiter"
    )
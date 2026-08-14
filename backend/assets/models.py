from django.db import models
from django.conf import settings


class Asset(models.Model):

    TYPE_CHOICES = [
        ("laptop", "Laptop"),
        ("pc", "PC"),
        ("monitor", "Monitor"),
        ("drucker", "Drucker"),
        ("sonstiges", "Sonstiges"),
    ]

    STATUS_CHOICES = [
        ("verfuegbar", "Verfügbar"),
        ("zugewiesen", "Zugewiesen"),
        ("defekt", "Defekt"),
    ]

    # Name des Geräts
    # Beispiel: "Dell Latitude 5540"
    name = models.CharField(max_length=200)

    # Welche Art Gerät?
    device_type = models.CharField(
        max_length=30,
        choices=TYPE_CHOICES
    )

    # Inventarnummer
    # unique=True bedeutet:
    # Diese Nummer darf nur einmal existieren.
    inventory_number = models.CharField(
        max_length=100,
        unique=True
    )

    # Aktueller Zustand des Geräts
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default="verfuegbar"
    )

    # Welchem Mitarbeiter gehört / ist das Gerät zugewiesen?
    #
    # Das Feld darf leer sein,
    # weil ein Gerät auch noch niemandem zugewiesen sein kann.
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_assets"
    )

    # Wann wurde das Gerät in NexaDesk eingetragen?
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
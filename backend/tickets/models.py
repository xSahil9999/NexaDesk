from django.db import models
from django.conf import settings


class Ticket(models.Model):

    # -----------------------------
    # PRIORITÄTEN
    # -----------------------------

    PRIORITY_CHOICES = [
        ("niedrig", "Niedrig"),
        ("mittel", "Mittel"),
        ("hoch", "Hoch"),
    ]

    # -----------------------------
    # STATUS
    # -----------------------------

    STATUS_CHOICES = [
        ("offen", "Offen"),
        ("bearbeitung", "In Bearbeitung"),
        ("erledigt", "Erledigt"),
    ]


    # -----------------------------
    # TITEL
    # -----------------------------

    # Kurzer Titel vom Ticket.
    # Beispiel:
    # "Drucker funktioniert nicht"
    title = models.CharField(
        max_length=200
    )


    # -----------------------------
    # BESCHREIBUNG
    # -----------------------------

    # Hier kann der Mitarbeiter genauer erklären,
    # was das Problem ist.
    description = models.TextField()


    # -----------------------------
    # PRIORITÄT
    # -----------------------------

    # Hier wird gespeichert, wie wichtig das Ticket ist.
    #
    # Möglich:
    # niedrig
    # mittel
    # hoch
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default="mittel"
    )


    # -----------------------------
    # STATUS
    # -----------------------------

    # Zeigt, wie weit das Ticket bearbeitet wurde.
    #
    # offen
    # in Bearbeitung
    # erledigt
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="offen"
    )


    # -----------------------------
    # WER HAT DAS TICKET ERSTELLT?
    # -----------------------------

    # Verbindet das Ticket mit einem Benutzer.
    #
    # Beispiel:
    # Benutzer Achmad erstellt Ticket Nummer 5.
    #
    # settings.AUTH_USER_MODEL bedeutet:
    # Benutze unser eigenes User-Modell aus users/models.py.
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_tickets"
    )


    # -----------------------------
    # WELCHER TECHNIKER BEARBEITET ES?
    # -----------------------------

    # Hier können wir später einen Techniker
    # dem Ticket zuweisen.
    #
    # null=True bedeutet:
    # Es MUSS noch kein Techniker vorhanden sein.
    #
    # blank=True bedeutet:
    # Das Feld darf in Formularen leer bleiben.
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tickets"
    )


    # -----------------------------
    # ERSTELLUNGSZEIT
    # -----------------------------

    # Django speichert automatisch,
    # wann das Ticket erstellt wurde.
    created_at = models.DateTimeField(
        auto_now_add=True
    )


    # -----------------------------
    # LETZTE ÄNDERUNG
    # -----------------------------

    # Django aktualisiert automatisch die Zeit,
    # wenn das Ticket verändert wird.
    updated_at = models.DateTimeField(
        auto_now=True
    )


    # -----------------------------
    # ANZEIGE DES TICKETS
    # -----------------------------

    # Wenn Django ein Ticket irgendwo als Text anzeigen muss,
    # benutzt Django den Titel.
    #
    # Statt:
    # Ticket object (1)
    #
    # sehen wir zum Beispiel:
    # Drucker funktioniert nicht
    def __str__(self):
        return self.title
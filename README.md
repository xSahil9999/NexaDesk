# NexaDesk

NexaDesk ist ein Django-basiertes IT-Service- und Asset-Management-System für Unternehmen.

## Features
- Benutzerregistrierung und Login
- Rollenverwaltung: Mitarbeiter, Techniker, Admin
- Ticket-Erstellung und Ticket-Verwaltung
- Ticket-Status: offen, in Bearbeitung, erledigt
- Technikerbereich mit Ticket-Übergabe und Statusänderung
- Geräteverwaltung mit Inventarnummern und Zuweisung
- Berechtigungsschutz für technische Funktionen

## Technologien
- Python
- Django
- SQLite (für lokale Entwicklung)
- HTML + CSS

## Projektstruktur
- backend/ - Django-Projekt und Apps
- frontend/ - HTML-Templates

## Lokal starten

Du brauchst Git und Python 3 mit pip. Getestet mit Python 3.13 und Django 5.2.7.

```sh
git clone https://github.com/xSahil9999/NexaDesk.git
cd NexaDesk/backend
```

Erstelle im Backend-Verzeichnis eine virtuelle Umgebung und aktiviere sie.

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux und macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Installiere Django, prüfe die Konfiguration und richte die lokale SQLite-Datenbank ein.

```sh
python -m pip install "Django>=5.2,<5.3"
python manage.py check
python manage.py migrate
python manage.py runserver
```

Öffne die [Registrierung](http://127.0.0.1:8000/register/) oder die
[Anmeldung](http://127.0.0.1:8000/login/). Für die Startadresse `/` ist
keine Ansicht eingerichtet.

Mit `Strg+C` beendest du den Entwicklungsserver.

## Projektidee
NexaDesk hilft Unternehmen dabei, IT-Probleme und Geräte zentral zu verwalten. Mitarbeiter melden Tickets, Techniker bearbeiten sie und die Firma sieht auf einen Blick, welchem Mitarbeiter welches Gerät zugeordnet ist.

## Status
Das Projekt ist als MVP/Portfolio-Projekt im Aufbau und eignet sich gut für Vorstellung in GitHub, Bewerbung oder Lernprojekt.

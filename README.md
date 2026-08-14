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

## Lokale Ausführung
1. In das Backend-Verzeichnis wechseln
   ```bash
   cd backend
   ```
2. Virtuelle Umgebung aktivieren (falls vorhanden)
3. Abhängigkeiten installieren
   ```bash
   pip install django
   ```
4. Datenbank migrieren
   ```bash
   python manage.py migrate
   ```
5. Entwicklungsserver starten
   ```bash
   python manage.py runserver
   ```
6. Browser öffnen:
   ```text
   http://127.0.0.1:8000/
   ```

## Projektidee
NexaDesk hilft Unternehmen dabei, IT-Probleme und Geräte zentral zu verwalten. Mitarbeiter melden Tickets, Techniker bearbeiten sie und die Firma sieht auf einen Blick, welchem Mitarbeiter welches Gerät zugeordnet ist.

## Status
Das Projekt ist als MVP/Portfolio-Projekt im Aufbau und eignet sich gut für Vorstellung in GitHub, Bewerbung oder Lernprojekt.

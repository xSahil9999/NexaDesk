from django.shortcuts import render, redirect

# Holt unser eigenes Registrierungsformular aus forms.py.
from .forms import RegisterForm

# authenticate prüft Benutzername + Passwort.
# login meldet den Benutzer wirklich bei Django an.
from django.contrib.auth import authenticate, login


# --------------------------------------------------
# REGISTRIERUNG
# --------------------------------------------------

# Diese Funktion kümmert sich um die Registrierungsseite.
# "request" ist die Anfrage, die vom Browser zu Django kommt.
def register(request):

    # Prüft:
    # Hat der Browser das Formular abgeschickt?
    #
    # POST bedeutet:
    # Der Benutzer hat Daten an Django geschickt.
    if request.method == "POST":

        # request.POST enthält die Daten aus dem HTML-Formular.
        #
        # Zum Beispiel:
        # username
        # email
        # password1
        # password2
        #
        # Diese Daten geben wir an unser RegisterForm.
        form = RegisterForm(request.POST)

        # Django prüft jetzt:
        # Sind alle Eingaben gültig?
        #
        # Zum Beispiel:
        # - Sind die Passwörter gleich?
        # - Ist der Benutzername erlaubt?
        # - Fehlen Pflichtfelder?
        if form.is_valid():

            # Wenn alles richtig ist,
            # wird der neue Benutzer in der Datenbank gespeichert.
            form.save()

            # Nach erfolgreicher Registrierung
            # schicken wir den Benutzer zur Login-Seite.
            return redirect("login")

    # Wenn KEIN POST kommt:
    #
    # Das passiert normalerweise,
    # wenn der Benutzer die Seite einfach nur öffnet.
    else:

        # Dann erstellen wir ein LEERES Registrierungsformular.
        form = RegisterForm()

    # Zeigt die HTML-Datei register.html an.
    #
    # {"form": form}
    # gibt unser Python-Formular an die HTML-Seite weiter.
    return render(
        request,
        "users/register.html",
        {"form": form}
    )


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

# Diese Funktion kümmert sich um die Anmeldung.
def login_view(request):

    # Wieder prüfen wir:
    # Hat der Benutzer das Login-Formular abgeschickt?
    if request.method == "POST":

        # Holt aus den POST-Daten den Wert
        # vom HTML-Feld name="username".
        username = request.POST.get("username")

        # Holt aus den POST-Daten den Wert
        # vom HTML-Feld name="password".
        password = request.POST.get("password")

        # authenticate fragt Django:
        #
        # "Gibt es einen Benutzer mit diesem
        # Benutzernamen und diesem Passwort?"
        #
        # Wenn JA:
        # user enthält den gefundenen Benutzer.
        #
        # Wenn NEIN:
        # user ist None.
        user = authenticate(
            request,
            username=username,
            password=password
        )

        # Prüft:
        # Wurde wirklich ein Benutzer gefunden?
        if user is not None:

            # Meldet diesen Benutzer bei Django an.
            #
            # Django merkt sich danach:
            # "Dieser Browser gehört zu diesem eingeloggten Benutzer."
            login(request, user)

            # Für den Moment zeigen wir wieder die Login-Seite an,
            # aber geben mit, dass der Login erfolgreich war.
            #
            # Später ersetzen wir das durch:
            # return redirect("dashboard")
            return render(
                request,
                "users/login.html",
                {"login_success": True}
            )

        # Wenn user == None ist,
        # waren Benutzername oder Passwort falsch.
        else:

            # Wir zeigen die Login-Seite erneut an
            # und geben eine Fehlermeldung an das HTML weiter.
            return render(
                request,
                "users/login.html",
                {"error": "Benutzername oder Passwort ist falsch."}
            )

    # Wenn die Seite nur geöffnet wurde
    # und noch kein Formular abgeschickt wurde:
    return render(
        request,
        "users/login.html"
    )
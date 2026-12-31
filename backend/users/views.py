from django.shortcuts import render, redirect

# Holt unser eigenes Registrierungsformular aus forms.py.
from .forms import RegisterForm

# authenticate prüft Benutzername + Passwort.
# login meldet den Benutzer wirklich bei Django an.
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def home(request):
    return redirect("dashboard" if request.user.is_authenticated else "login")


# --------------------------------------------------
# REGISTRIERUNG
# --------------------------------------------------

def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("login")

    else:

        form = RegisterForm()

    return render(
        request,
        "registrieren.html",
        {"form": form}
    )


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("dashboard")
            

        else:

            return render(
                request,
                "login.html",
                {"error": "Benutzername oder Passwort ist falsch."}
            )

    return render(
        request,
        "login.html"
    )






@login_required(login_url="login")
def dashboard(request):
    return render(request, "dashboard.html")

def logout_view(request):
    logout(request)
    return redirect("login")

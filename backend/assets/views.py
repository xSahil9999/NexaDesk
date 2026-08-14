from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .forms import AssetForm
from .models import Asset


@login_required(login_url="login")
def create_asset(request):

    # Nur Techniker und Admin dürfen Geräte anlegen.
    if request.user.role not in ["Techniker", "Admin"]:
        return redirect("dashboard")

    if request.method == "POST":
        form = AssetForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("dashboard")

    else:
        form = AssetForm()

    return render(
        request,
        "asset_erstellen.html",
        {"form": form}
    )

@login_required(login_url="login")
def asset_list(request):

    # Nur Techniker und Admin dürfen alle Geräte sehen.
    if request.user.role not in ["Techniker", "Admin"]:
        return redirect("dashboard")

    # Alle Geräte aus der Datenbank holen.
    assets = Asset.objects.all()

    return render(
        request,
        "geraete.html",
        {"assets": assets}
    )
@login_required(login_url="login")
def edit_asset(request, asset_id):

    # Nur Techniker und Admin.
    if request.user.role not in ["Techniker", "Admin"]:
        return redirect("dashboard")

    # Gerät mit dieser ID aus der Datenbank holen.
    asset = get_object_or_404(
        Asset,
        id=asset_id
    )

    if request.method == "POST":

        form = AssetForm(
            request.POST,
            instance=asset
        )

        if form.is_valid():
            form.save()
            return redirect("asset_list")

    else:

        form = AssetForm(
            instance=asset
        )

    return render(
        request,
        "geraet_bearbeiten.html",
        {
            "form": form,
            "asset": asset
        }
    )
from django.urls import path
from . import views


urlpatterns = [
    path(
        "create/",
        views.create_asset,
        name="create_asset"
    ),
    path(
    "",
    views.asset_list,
    name="asset_list"
),
path(
    "edit/<int:asset_id>/",
    views.edit_asset,
    name="edit_asset"
),
]
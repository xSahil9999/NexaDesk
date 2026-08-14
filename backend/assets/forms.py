from django.forms import ModelForm
from .models import Asset


class AssetForm(ModelForm):
    class Meta:
        model = Asset
        fields = [
            "name",
            "device_type",
            "inventory_number",
            "status",
            "assigned_to",
        ]
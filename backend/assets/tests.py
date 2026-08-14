from django.test import TestCase
from django.urls import reverse

from users.models import User


class AssetViewTests(TestCase):
    def test_technician_can_open_asset_overview(self):
        user = User.objects.create_user(
            username="techuser",
            email="tech@example.com",
            password="securepass123",
            role="Techniker",
        )

        self.client.force_login(user)
        response = self.client.get(reverse("asset_list"))

        self.assertEqual(response.status_code, 200)

    def test_employee_is_redirected_from_asset_overview(self):
        user = User.objects.create_user(
            username="employee",
            email="employee@example.com",
            password="securepass123",
            role="Mitarbeiter",
        )

        self.client.force_login(user)
        response = self.client.get(reverse("asset_list"))

        self.assertEqual(response.status_code, 302)

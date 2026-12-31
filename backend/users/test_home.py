from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class HomeRedirectTests(TestCase):
    def test_guest_is_redirected_to_login(self):
        self.assertRedirects(self.client.get("/"), reverse("login"))

    def test_authenticated_user_is_redirected_to_dashboard(self):
        user = get_user_model().objects.create_user(username="alex")
        self.client.force_login(user)
        self.assertRedirects(self.client.get("/"), reverse("dashboard"))

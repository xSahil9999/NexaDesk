from django.contrib.auth import SESSION_KEY, get_user_model
from django.test import TestCase
from django.urls import reverse


User = get_user_model()


class RegistrationTests(TestCase):
    def setUp(self):
        self.data = {
            "username": "alex",
            "email": "alex@example.org",
            "role": "Mitarbeiter",
            "password1": "OnlyForTests!413",
            "password2": "OnlyForTests!413",
        }

    def test_registration_creates_user_and_redirects_to_login(self):
        response = self.client.post(reverse("register"), self.data)
        self.assertRedirects(response, reverse("login"))
        user = User.objects.get(username=self.data["username"])
        self.assertEqual(user.email, self.data["email"])
        self.assertTrue(user.check_password(self.data["password1"]))

    def test_mismatched_passwords_do_not_create_user(self):
        self.data["password2"] = "DifferentPassword!87"
        response = self.client.post(reverse("register"), self.data)
        self.assertEqual(response.status_code, 200)
        self.assertIn("password2", response.context["form"].errors)
        self.assertFalse(User.objects.exists())


class LoginTests(TestCase):
    def setUp(self):
        self.credentials = {"username": "alex", "password": "OnlyForTests!413"}
        self.user = User.objects.create_user(**self.credentials)

    def test_login_starts_session_and_opens_dashboard(self):
        response = self.client.post(reverse("login"), self.credentials)
        self.assertRedirects(response, reverse("dashboard"))
        self.assertEqual(self.client.session[SESSION_KEY], str(self.user.pk))

    def test_wrong_password_keeps_user_logged_out(self):
        self.credentials["password"] = "incorrect"
        response = self.client.post(reverse("login"), self.credentials)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "login.html")
        self.assertNotIn(SESSION_KEY, self.client.session)

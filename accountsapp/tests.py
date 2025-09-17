from django.contrib.auth import get_user_model
from django.test import TestCase


class CustomUserTests(TestCase):
    def test_create_user(self):
        User = get_user_model()
        user = User.objects.create_user(username="will", email="test1@mail.ru", password="testpass123")

        self.assertEqual(user.username, "will")
        self.assertEqual(user.email, "test1@mail.ru")
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_create_superuser(self):
        User = get_user_model()
        user = User.objects.create_superuser(username="superadmin", email="superadmin@mail.ru", password="testpass123")

        self.assertEqual(user.username, "superadmin")
        self.assertEqual(user.email, "superadmin@mail.ru")
        self.assertTrue(user.is_active)
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)

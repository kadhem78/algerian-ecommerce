from django.test import TestCase
from django.contrib.auth import get_user_model
from .services import add_to_customers, add_to_moderators, remove_from_moderators
from .models import CustomerProfile

customUser = get_user_model()


class GroupServiceTests(TestCase):
    def test_add_to_customer_create_profile(self):
        user = customUser.objects.create_user(
            username="test", email="test@gmail.com", password="testpass"
        )
        add_to_customers(user)
        self.assertTrue(user.groups.filter(name="customer").exists())
        self.assertTrue(CustomerProfile.objects.filter(user=user).exists())

    def test_add_and_remove_from_moderator(self):
        user = customUser.objects.create_user(
            username="test", email="test@gmail.com", password="testpass"
        )
        add_to_moderators(user)
        self.assertTrue(user.groups.filter(name="moderator").exists())
        remove_from_moderators(user)
        self.assertFalse(user.groups.filter(name="moderator").exists())

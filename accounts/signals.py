from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from .models import CustomUser, CustomerProfile
from django.contrib.auth.models import Group


@receiver(m2m_changed, sender=CustomUser.groups.through)
def create_profile_on_group_add(sender, instance, action, pk_set, **kwargs):
    if action == "post_add":
        for group_id in pk_set:
            group = Group.objects.get(id=group_id)
            if group.name == "customer":
                CustomerProfile.objects.get_or_create(user=instance)

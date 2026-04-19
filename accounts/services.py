from django.contrib.auth.models import Group


def add_to_customers(user):
    group, created = Group.objects.get_or_create(name="customer")
    user.groups.add(group)


def add_to_moderators(user):
    group, created = Group.objects.get_or_create(name="moderator")
    user.groups.add(group)


def remove_from_moderators(user):
    group, created = Group.objects.get_or_create(name="moderator")
    user.groups.remove(group)

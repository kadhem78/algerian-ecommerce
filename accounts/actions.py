from django.contrib import admin, messages
from .services import add_to_moderators, remove_from_moderators


@admin.action(description="add user to moderators group")
def make_moderator(modeladmin, request, queryset):

    for user in queryset:
        add_to_moderators(user)
    count = queryset.count()
    suffix = (
        "s was successfully marked as moderators"
        if count > 1
        else " was successfully marked as moderator."
    )
    modeladmin.message_user(
        request,
        f"{count} user{suffix}",
        messages.SUCCESS,
    )


@admin.action(description="remove user from moderators group")
def ban_moderator(modeladmin, request, queryset):
    for user in queryset:
        remove_from_moderators(user)
    count = queryset.count()
    suffix = (
        "s was successfully banned from moderator"
        if count > 1
        else " was successfully banned from moderator."
    )
    modeladmin.message_user(
        request,
        f"{count} user{suffix}",
        messages.SUCCESS,
    )

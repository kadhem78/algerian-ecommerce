from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, CustomerProfile
from .forms import AdminUserCreationForm, AdminUserChangeForm
from django.contrib.auth.models import Group
from .actions import make_moderator, ban_moderator


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    add_form = AdminUserCreationForm
    form = AdminUserChangeForm
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "password1",
                    "password2",
                    "first_name",
                    "last_name",
                    "email",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                    "is_moderator",
                ),
            },
        ),
    )
    fieldsets = UserAdmin.fieldsets + (
        (
            "Roles",
            {
                "fields": ("is_moderator",),
            },
        ),
    )
    actions = [make_moderator, ban_moderator]

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        is_moderator = form.cleaned_data["is_moderator"]
        user = form.instance
        if is_moderator:
            group, created = Group.objects.get_or_create(name="moderator")
            user.groups.add(group)
        else:
            group = Group.objects.filter(name="moderator").first()
            if group:
                user.groups.remove(group)
                group, created = Group.objects.get_or_create(name="customer")
                user.groups.add(group)


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    model = CustomerProfile

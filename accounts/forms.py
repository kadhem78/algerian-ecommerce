from allauth.account.forms import SignupForm
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser
from django import forms
from .services import add_to_customers


class AdminUserCreationForm(UserCreationForm):
    is_moderator = forms.BooleanField(required=False)

    class Meta:
        model = CustomUser
        fields = "__all__"


class AdminUserChangeForm(UserChangeForm):
    is_moderator = forms.BooleanField(required=False)

    class Meta:
        model = CustomUser
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["is_moderator"].initial = self.instance.groups.filter(
                name="moderator"
            ).exists()


class CustomSignupForm(SignupForm):
    def save(self, request):
        user = super().save(request)
        add_to_customers(user)

        return user

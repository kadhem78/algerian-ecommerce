# logout :
ACCOUNT_LOGOUT_ON_PASSWORD_CHANGE = True

# login :
ACCOUNT_LOGIN_METHODS = {"email"}


# signup :
ACCOUNT_SIGNUP_FIELDS = ["email*", "password1*", "password2*"]


# emails :
ACCOUNT_UNIQUE_EMAIL = True
ACCOUNT_CHANGE_EMAIL = True


AUTHENTICATION_BACKENDS = [
    # Needed to login by username in Django admin, regardless of `allauth`
    "django.contrib.auth.backends.ModelBackend",
    # `allauth` specific authentication methods, such as login by email
    "allauth.account.auth_backends.AuthenticationBackend",
]

ACCOUNT_FORMS = {
    "signup": "accounts.forms.CustomSignupForm",
}

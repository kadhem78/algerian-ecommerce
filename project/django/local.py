from .base import *
from project.env import env

DEBUG = env.bool("DJANGO_DEBUG", default=True)

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
INSTALLED_APPS += ["django_browser_reload"]
MIDDLEWARE += [
    "django_browser_reload.middleware.BrowserReloadMiddleware",
]

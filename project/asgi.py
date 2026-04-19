"""
ASGI config for project project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
from project.env import env, BASE_DIR

env.read_env(os.path.join(BASE_DIR, ".env"))


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.django.production")

application = get_asgi_application()

"""
API URL routes for the itian app.

Provides:
  /api/trainees/         - list / create
  /api/trainees/<pk>/    - retrieve / update / delete
  /api/login/            - obtain auth token
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from .api_views import TraineeViewSet

router = DefaultRouter()
router.register("trainees", TraineeViewSet, basename="trainee-api")

urlpatterns = [
    path("", include(router.urls)),
    path("login/", obtain_auth_token, name="api_login"),
]

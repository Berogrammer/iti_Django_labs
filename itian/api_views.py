"""
DRF API views for Trainee CRUD.

Uses ModelViewSet for full REST API (list, create, retrieve, update, delete).
Token authentication required for write operations.
"""

from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication

from .models import Trainee
from .serializers import TraineeSerializer


class TraineeViewSet(viewsets.ModelViewSet):
    """Full CRUD API for trainees."""

    queryset = Trainee.objects.select_related("course").order_by("-id")
    serializer_class = TraineeSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

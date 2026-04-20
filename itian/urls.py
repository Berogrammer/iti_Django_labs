"""
App-level URL routes for trainees.

Wire these into the project urls.py with include().
"""

from django.urls import path

from . import views

urlpatterns = [
    path("trainees/", views.trainee_list, name="trainee_list"),
    path("trainee/<int:pk>/", views.trainee_detail, name="trainee_detail"),
    path("trainee/add/", views.trainee_add, name="trainee_add"),
    path("trainee/update/<int:pk>/", views.trainee_update, name="trainee_update"),
    path("trainee/delete/<int:pk>/", views.trainee_delete, name="trainee_delete"),
]

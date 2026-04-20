"""
Register Trainee model so staff can manage it at /admin/.
"""

from django.contrib import admin

from .models import Trainee


@admin.register(Trainee)
class TraineeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "age", "course")
    list_filter = ("course",)
    search_fields = ("name", "email")

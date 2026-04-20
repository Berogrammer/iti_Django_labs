"""
Register Course model so staff can manage it at /admin/.
"""

from django.contrib import admin

from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name",)

"""
Register models so staff can manage them at /admin/.
"""

from django.contrib import admin

from .models import Course, Trainee


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Trainee)
class TraineeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "age", "course")
    list_filter = ("course",)
    search_fields = ("name", "email")

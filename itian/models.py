"""
Database models for the trainee management system.

Trainee: a person enrolled in exactly one course (ForeignKey to courses.Course).
"""

from django.db import models

from courses.models import Course


class Trainee(models.Model):
    """Someone enrolled in training; linked to one Course."""

    name = models.CharField(max_length=200)
    email = models.EmailField()
    age = models.PositiveIntegerField()
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="trainees",
    )

    def __str__(self):
        return self.name

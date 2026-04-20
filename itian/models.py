"""
Database models for the trainee management system.

Course: a simple catalog entry (e.g. "Python Web", "Django Basics").
Trainee: a person enrolled in exactly one course (ForeignKey).
"""

from django.db import models


class Course(models.Model):
    """A training program or subject a trainee can be assigned to."""

    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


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

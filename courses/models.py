"""
Database models for the courses app.

Course: a simple catalog entry (e.g. "Python Web", "Django Basics").
"""

from django.db import models


class Course(models.Model):
    """A training program or subject a trainee can be assigned to."""

    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

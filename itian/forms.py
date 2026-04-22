"""
Forms for creating and editing Trainee records.

We use a ModelForm so fields match the model and saving is one call: form.save().
Extra validation lives in clean_<field>() methods.
"""

from django import forms

from .models import Trainee


class TraineeForm(forms.ModelForm):
    """
    Create or update a Trainee; validation errors show in the template.
    """

    class Meta:
        model = Trainee
        fields = ["name", "email", "age"]

    def clean_email(self):
        """
        Email is required and must not be only whitespace.
        """

        email = self.cleaned_data.get("email", "")
        email = email.strip()
        if not email:
            raise forms.ValidationError("Email is required.")
        return email

    def clean_age(self):
        """
        Business rule: age must be a positive number.
        """

        age = self.cleaned_data.get("age")
        if age is not None and age <= 0:
            raise forms.ValidationError("Age must be greater than zero.")
        return age


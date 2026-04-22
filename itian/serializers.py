from rest_framework import serializers
from .models import Trainee


class TraineeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trainee
        fields = ['id', 'name', 'email', 'age', 'course']

    def validate_email(self, value):
        if not value:
            raise serializers.ValidationError('Email is required.')
        return value

    def validate_age(self, value):
        if value <= 0:
            raise serializers.ValidationError('Age must be positive.')
        return value


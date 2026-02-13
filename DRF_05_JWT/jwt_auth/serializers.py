from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        # fields = ['id', 'name', 'roll', 'city', 'age', 'DOB', 'department']  # Specify fields
        # OR use this to include all fields:
        fields = '__all__'
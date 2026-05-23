# serializers.py
from rest_framework import serializers
from .models import School, Course

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    school_name = serializers.CharField(source='school.name', read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'name', 'school', 'school_name']

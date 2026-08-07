from rest_framework import serializers

from apps.courses.models import Course


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ('id', 'course_name', 'teacher', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')

from rest_framework import serializers

from apps.courses.models import Course
from apps.students.models import Student


class StudentSerializer(serializers.ModelSerializer):
    course_name = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = (
            'id', 'student_code', 'first_name', 'last_name', 'gender', 'date_of_birth', 'phone',
            'address', 'parent_name', 'parent_phone', 'course', 'course_name', 'photo', 'enrollment_date',
            'status', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at', 'enrollment_date')

    def get_course_name(self, obj):
        return obj.course.course_name if obj.course else None

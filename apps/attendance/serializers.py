from rest_framework import serializers

from apps.attendance.models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ('id', 'student', 'course', 'date', 'status', 'created_by')
        read_only_fields = ('id',)

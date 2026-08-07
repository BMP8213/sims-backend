from rest_framework import permissions, viewsets

from apps.accounts.permissions import IsAdminOrTeacherUser
from apps.attendance.models import Attendance
from apps.attendance.serializers import AttendanceSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related('student', 'course', 'created_by').all()
    serializer_class = AttendanceSerializer

    def get_permissions(self):
        if self.action in {'list', 'retrieve'}:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [IsAdminOrTeacherUser]
        return [permission() for permission in permission_classes]

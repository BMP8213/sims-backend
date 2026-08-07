from rest_framework import permissions, viewsets

from apps.accounts.permissions import IsAdminOrTeacherUser
from apps.courses.models import Course
from apps.courses.serializers import CourseSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related('teacher').all()
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.action in {'list', 'retrieve'}:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [IsAdminOrTeacherUser]
        return [permission() for permission in permission_classes]

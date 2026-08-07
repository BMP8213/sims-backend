from rest_framework import filters, pagination, permissions, viewsets
from rest_framework.permissions import AllowAny

from apps.accounts.permissions import IsAdminOrCashierUser
from apps.students.models import Student
from apps.students.serializers import StudentSerializer


class StudentPagination(pagination.PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related('course').all()
    serializer_class = StudentSerializer
    pagination_class = StudentPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['student_code', 'first_name', 'last_name', 'phone']
    ordering_fields = ['created_at', 'first_name', 'student_code']
    ordering = ['-created_at']

    def get_permissions(self):
        if self.action in {'list', 'retrieve'}:
            # permission_classes = [permissions.IsAuthenticated]
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminOrCashierUser]
        return [permission() for permission in permission_classes]

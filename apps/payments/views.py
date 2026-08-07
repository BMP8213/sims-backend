from rest_framework import permissions, viewsets

from apps.accounts.permissions import IsAdminOrCashierUser
from apps.payments.models import Payment
from apps.payments.serializers import PaymentSerializer


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related('student', 'received_by').all()
    serializer_class = PaymentSerializer

    def get_permissions(self):
        if self.action in {'list', 'retrieve'}:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = [IsAdminOrCashierUser]
        return [permission() for permission in permission_classes]

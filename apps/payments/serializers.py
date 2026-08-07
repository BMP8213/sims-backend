from rest_framework import serializers

from apps.payments.models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ('id', 'student', 'amount', 'payment_date', 'month', 'status', 'received_by', 'remarks')
        read_only_fields = ('id', 'payment_date')

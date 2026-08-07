from django.db import models

from apps.accounts.models import User
from apps.students.models import Student


class Payment(models.Model):
    STATUS_CHOICES = [('Paid', 'Paid'), ('Pending', 'Pending'), ('Overdue', 'Overdue')]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    month = models.CharField(max_length=20)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    received_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='payments_received')
    remarks = models.TextField(blank=True)

    class Meta:
        ordering = ('-payment_date',)

    def __str__(self):
        return f'{self.student} - {self.month} - {self.status}'

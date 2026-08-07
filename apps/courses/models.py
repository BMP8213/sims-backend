from django.db import models

from apps.accounts.models import User


class Course(models.Model):
    course_name = models.CharField(max_length=100)
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='courses')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('course_name',)

    def __str__(self):
        return self.course_name

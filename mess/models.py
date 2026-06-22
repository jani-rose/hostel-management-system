from django.db import models
from students.models import StudentProfile


class Mess(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Messes"

    def __str__(self):
        return self.name


class MessChangeRequest(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    current_mess = models.ForeignKey(
        Mess,
        on_delete=models.CASCADE,
        related_name='current_requests'
    )

    requested_mess = models.ForeignKey(
        Mess,
        on_delete=models.CASCADE,
        related_name='requested_requests'
    )

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Mess Change Request"
        verbose_name_plural = "Mess Change Requests"

    def __str__(self):
        return f"{self.student}"
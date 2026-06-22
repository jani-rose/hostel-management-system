from django.db import models
from students.models import StudentProfile


class Visitor(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Completed', 'Completed'),
    ]

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    visitor_name = models.CharField(max_length=100)

    relationship = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    visit_date = models.DateField()

    check_in = models.TimeField(
        blank=True,
        null=True
    )

    check_out = models.TimeField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return self.visitor_name
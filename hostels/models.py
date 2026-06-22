from django.db import models


class Hostel(models.Model):
    name = models.CharField(max_length=100)
    warden_name = models.CharField(max_length=100)
    warden_phone = models.CharField(max_length=15)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Room(models.Model):
    hostel = models.ForeignKey(
        Hostel,
        on_delete=models.CASCADE,
        related_name='rooms'
    )

    room_number = models.CharField(max_length=10)
    floor = models.PositiveIntegerField()
    capacity = models.PositiveIntegerField()
    occupancy = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.hostel.name} - Room {self.room_number}"


class RoomTransferRequest(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    student = models.ForeignKey(
        'students.StudentProfile',
        on_delete=models.CASCADE
    )

    current_room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name='current_room_requests'
    )

    requested_room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name='requested_room_requests'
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

    def __str__(self):
        return f"{self.student} - Room Transfer Request"
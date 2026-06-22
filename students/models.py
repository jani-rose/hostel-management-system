from django.db import models
from django.contrib.auth.models import User
from hostels.models import Room


class StudentProfile(models.Model):

    YEAR_CHOICES = [
        ('1', 'First Year'),
        ('2', 'Second Year'),
        ('3', 'Third Year'),
        ('4', 'Fourth Year'),
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    register_number = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True
    )

    phone = models.CharField(max_length=15, blank=True, default='')

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=True,
        default=''
    )

    department = models.CharField(max_length=100, blank=True, default='')

    year = models.CharField(
        max_length=1,
        choices=YEAR_CHOICES,
        blank=True,
        default=''
    )

    parent_name = models.CharField(max_length=100, blank=True, default='')

    parent_phone = models.CharField(max_length=15, blank=True, default='')

    address = models.TextField(blank=True, default='')

    photo = models.ImageField(
        upload_to='student_photos/',
        blank=True,
        null=True
    )

    room = models.ForeignKey(
        Room,
        on_delete=models.SET_NULL,
        blank=True,
        null=True
    )

    mess = models.ForeignKey(
        'mess.Mess',
        on_delete=models.SET_NULL,
        blank=True,
        null=True
    )

    def assign_to_room(self, new_room):
        old_room = self.room
        if old_room == new_room:
            return True
        if new_room and new_room.occupancy >= new_room.capacity:
            return False
        if old_room:
            old_room.occupancy = max(0, old_room.occupancy - 1)
            old_room.save()
        self.room = new_room
        self.save()
        if new_room:
            new_room.occupancy += 1
            new_room.save()
        return True

    def delete(self, *args, **kwargs):
        if self.room:
            self.room.occupancy = max(0, self.room.occupancy - 1)
            self.room.save()
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
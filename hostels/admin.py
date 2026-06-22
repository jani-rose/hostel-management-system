from django.contrib import admin
from .models import Hostel, Room, RoomTransferRequest

admin.site.register(Hostel)
admin.site.register(Room)
admin.site.register(RoomTransferRequest)
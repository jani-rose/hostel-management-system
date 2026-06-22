from django.contrib import admin
from .models import Mess, MessChangeRequest

admin.site.register(Mess)
admin.site.register(MessChangeRequest)
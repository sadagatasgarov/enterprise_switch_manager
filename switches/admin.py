from django.contrib import admin
from .models import NetworkDevice


@admin.register(NetworkDevice)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("name", "ip_address", "device_type")
    search_fields = ("name", "ip_address")


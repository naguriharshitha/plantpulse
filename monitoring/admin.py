from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import SensorLog, Alert


@admin.register(SensorLog)
class SensorLogAdmin(admin.ModelAdmin):
    list_display = ("timestamp", "temperature", "dp_pressure", "aqi", "vfd_frequency", "motor_current")
    list_filter = ("timestamp",)


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ("timestamp", "message", "severity", "resolved")
    list_filter = ("severity", "resolved")
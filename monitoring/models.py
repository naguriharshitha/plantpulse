from django.db import models


class SensorLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)

    temperature = models.FloatField()
    dp_pressure = models.FloatField()
    aqi = models.FloatField()
    vfd_frequency = models.FloatField()
    motor_current = models.FloatField()

    def __str__(self):
        return f"Log - {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"


class Alert(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    message = models.CharField(max_length=255)
    severity = models.CharField(max_length=20)  # Low / Medium / High
    resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.severity} - {self.message}"
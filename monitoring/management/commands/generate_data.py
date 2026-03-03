import random
from django.core.management.base import BaseCommand
from monitoring.models import SensorLog, Alert


class Command(BaseCommand):
    help = "Generate fake sensor data"

    def handle(self, *args, **kwargs):

        # Generate fake values
        temperature = random.uniform(20, 55)
        dp = random.uniform(100, 450)
        aqi = random.uniform(50, 350)
        frequency = random.uniform(20, 60)
        current = random.uniform(5, 25)

        # Save to SensorLog table
        SensorLog.objects.create(
            temperature=round(temperature, 2),
            dp_pressure=round(dp, 2),
            aqi=round(aqi, 2),
            vfd_frequency=round(frequency, 2),
            motor_current=round(current, 2)
        )

        # Alert conditions
        if dp > 350:
            Alert.objects.create(
                message="Filter Cleaning Required",
                severity="High"
            )

        if current > 18:
            Alert.objects.create(
                message="Motor Overload Warning",
                severity="Medium"
            )

        if temperature > 50:
            Alert.objects.create(
                message="High Temperature Detected",
                severity="High"
            )

        self.stdout.write(self.style.SUCCESS("Fake sensor data generated successfully!"))
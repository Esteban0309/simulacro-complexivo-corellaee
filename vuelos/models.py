from django.db import models

class Gate(models.Model):
    code = models.CharField(max_length=10, unique=True)
    terminal = models.CharField(max_length=20, unique=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code 

class Status(models.TextChoices):
        SCHEDULED = "scheduled", "scheduled"
        BOARDING = "boarding", "boarding"
        DEPARTED = "departed", "departed"
        DELAYED = "delayed", "delayed"
        CANCELLED = "cancelled", "cancelled"

class Flight(models.Model):
    gate = models.ForeignKey(Gate, on_delete=models.PROTECT, related_name="flights")
    flight_number = models.CharField(max_length=20)
    destination = models.CharField(max_length=20, unique=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.BOARDING)
    departure_time = models.DateTimeField(null=True, blank=True) 
    created_at= models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.gate.flight_number} {self.destination} ({self.status})"
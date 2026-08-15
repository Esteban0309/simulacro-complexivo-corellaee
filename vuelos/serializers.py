from rest_framework import serializers
from .models import Gate, Flight

class GateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gate
        fields = ["code", "terminal"]

class FlightSerializer(serializers.ModelSerializer):
    gate = serializers.CharField(source="gate", read_only=True)

    class Meta:
        model = Flight
        fields = ["gate", "flight_number", "destination", "status", "departure_time", "created_at"]
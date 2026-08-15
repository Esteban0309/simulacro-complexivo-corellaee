from rest_framework import serializers

class AirlaineSerializer(serializers.Serializer):
    _id = serializers.IntegerField() 
    name = serializers.CharField(max_length=120)
    code = serializers.CharField(required=True, allow_blank=True)
    country = serializers.CharField(max_length=120)
    is_active = serializers.BooleanField(default=True)
    created_at = serializers.DateTimeField(required=False)


class EventType:
        CREATED = "created"
        BOARDING_STARTED = "boarding_started"
        DEPARTED = "departed"
        DELAYED = "delayed"
        CANCELLED = "cancelled"

        CHOICES = [
            (CREATED, "created"),
            (BOARDING_STARTED, "boarding_started"),
            (DEPARTED, "departed"),
            (DELAYED, "delayed"),
            (CANCELLED, "cancelled"),
        ]

class FlightEventSerializer(serializers.Serializer):
    flight_id = serializers.IntegerField()        # ID de Vehiculo (Postgres)
    _id = serializers.CharField()       # ObjectId (string) de service_types
    event_type = serializers.ChoiceField(
        choices=EventType.CHOICES,
        default=EventType.CREATED
    )   # No se envía desde el cliente; el backend asigna la fecha actual al crear
    note = serializers.CharField(required=False, allow_blank=True)
    create_at = serializers.DateTimeField(required=False)
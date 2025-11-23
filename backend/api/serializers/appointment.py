from rest_framework import serializers
from api.models import Appointment, Patient


class AppointmentSerializer(serializers.ModelSerializer):
    """
    Serializer for Appointment model.
    """

    class Meta:
        model = Appointment
        fields = [
            'id',
            'patient',
            'doctor_name',
            'date',
            'time',
            'status',
            'notes',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_patient(self, value):
        """
        Validate that the patient exists.
        """
        if not Patient.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("Patient does not exist.")
        return value

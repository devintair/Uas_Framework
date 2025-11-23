from rest_framework import serializers
from api.models import Patient


class PatientSerializer(serializers.ModelSerializer):
    """
    Serializer for Patient model.
    """

    class Meta:
        model = Patient
        fields = [
            'id',
            'name',
            'birth_date',
            'gender',
            'phone',
            'address',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_phone(self, value):
        """
        Validate phone number uniqueness on update.
        """
        # Check if updating existing patient
        if self.instance:
            # Exclude current instance from uniqueness check
            if Patient.objects.exclude(id=self.instance.id).filter(phone=value).exists():
                raise serializers.ValidationError("A patient with this phone number already exists.")
        return value

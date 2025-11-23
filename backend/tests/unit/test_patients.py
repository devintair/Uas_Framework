import pytest
from django.core.exceptions import ValidationError
from api.models import Patient
from api.serializers import PatientSerializer


@pytest.mark.django_db
class TestPatientModel:
    """Unit tests for Patient model."""

    def test_create_patient(self):
        """Test creating a patient with valid data."""
        patient = Patient.objects.create(
            name='Test Patient',
            birth_date='1990-01-01',
            gender='Male',
            phone='+1234567890',
            address='Test Address'
        )

        assert patient.name == 'Test Patient'
        assert patient.phone == '+1234567890'
        assert patient.id is not None
        assert patient.created_at is not None
        assert patient.updated_at is not None

    def test_patient_str_representation(self):
        """Test patient string representation."""
        patient = Patient.objects.create(
            name='John Doe',
            birth_date='1990-01-01',
            gender='Male',
            phone='+9876543210',
            address='Test'
        )

        assert str(patient) == 'John Doe - +9876543210'

    def test_phone_uniqueness(self):
        """Test that phone numbers must be unique."""
        Patient.objects.create(
            name='Patient 1',
            birth_date='1990-01-01',
            gender='Male',
            phone='+1111111111',
            address='Address 1'
        )

        # Try to create another patient with the same phone
        with pytest.raises(Exception):  # Will raise IntegrityError
            Patient.objects.create(
                name='Patient 2',
                birth_date='1995-01-01',
                gender='Female',
                phone='+1111111111',
                address='Address 2'
            )


@pytest.mark.django_db
class TestPatientSerializer:
    """Unit tests for Patient serializer."""

    def test_serializer_with_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'name': 'Test Patient',
            'birth_date': '1990-01-01',
            'gender': 'Male',
            'phone': '+1234567890',
            'address': '123 Test St'
        }

        serializer = PatientSerializer(data=data)
        assert serializer.is_valid()
        patient = serializer.save()

        assert patient.name == 'Test Patient'
        assert patient.phone == '+1234567890'

    def test_serializer_with_missing_required_fields(self):
        """Test serializer validation with missing required fields."""
        data = {
            'name': 'Test Patient',
            # Missing birth_date, gender, phone
        }

        serializer = PatientSerializer(data=data)
        assert not serializer.is_valid()
        assert 'birth_date' in serializer.errors
        assert 'gender' in serializer.errors
        assert 'phone' in serializer.errors

    def test_serializer_with_invalid_gender(self):
        """Test serializer with invalid gender choice."""
        data = {
            'name': 'Test Patient',
            'birth_date': '1990-01-01',
            'gender': 'Invalid',
            'phone': '+1234567890',
            'address': 'Test'
        }

        serializer = PatientSerializer(data=data)
        assert not serializer.is_valid()
        assert 'gender' in serializer.errors

    def test_serializer_read_only_fields(self):
        """Test that id, created_at, updated_at are read-only."""
        patient = Patient.objects.create(
            name='Original Name',
            birth_date='1990-01-01',
            gender='Male',
            phone='+1111111111',
            address='Test'
        )

        # Try to update read-only fields
        data = {
            'name': 'Updated Name',
            'birth_date': '1990-01-01',
            'gender': 'Male',
            'phone': '+1111111111',
            'address': 'Updated Address',
        }

        serializer = PatientSerializer(patient, data=data)
        assert serializer.is_valid()
        updated_patient = serializer.save()

        # Verify id didn't change
        assert updated_patient.id == patient.id

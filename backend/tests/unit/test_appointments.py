import pytest
from django.core.exceptions import ValidationError
from api.models import Patient, Appointment
from api.serializers import AppointmentSerializer
from datetime import date, time


@pytest.mark.django_db
class TestAppointmentModel:
    """Unit tests for Appointment model."""

    def setup_method(self):
        """Set up test patient for appointments."""
        self.patient = Patient.objects.create(
            name='Test Patient',
            birth_date='1990-01-01',
            gender='Male',
            phone='+1234567890',
            address='Test Address'
        )

    def test_create_appointment(self):
        """Test creating an appointment with valid data."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Test',
            date='2025-12-01',
            time='10:00:00',
            status='Scheduled',
            notes='Test appointment'
        )

        assert appointment.doctor_name == 'Dr. Test'
        assert appointment.status == 'Scheduled'
        assert appointment.id is not None
        assert appointment.created_at is not None
        assert appointment.updated_at is not None

    def test_appointment_str_representation(self):
        """Test appointment string representation."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Smith',
            date='2025-11-25',
            time='14:30:00',
            status='Scheduled',
            notes=''
        )

        expected_str = f"{self.patient.name} - Dr. Smith on 2025-11-25 at 14:30:00"
        assert str(appointment) == expected_str

    def test_appointment_cascade_delete(self):
        """Test that deleting a patient cascades to appointments."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Jones',
            date='2025-12-05',
            time='11:00:00',
            status='Scheduled'
        )

        patient_id = self.patient.id
        appointment_id = appointment.id

        # Delete the patient
        self.patient.delete()

        # Verify the appointment was also deleted (cascade)
        assert not Appointment.objects.filter(id=appointment_id).exists()
        assert not Patient.objects.filter(id=patient_id).exists()


@pytest.mark.django_db
class TestAppointmentSerializer:
    """Unit tests for Appointment serializer."""

    def setup_method(self):
        """Set up test patient for appointments."""
        self.patient = Patient.objects.create(
            name='Test Patient',
            birth_date='1990-01-01',
            gender='Male',
            phone='+9876543210',
            address='Test Address'
        )

    def test_serializer_with_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'patient': self.patient.id,
            'doctor_name': 'Dr. Test',
            'date': '2025-12-01',
            'time': '10:00:00',
            'status': 'Scheduled',
            'notes': 'Test notes'
        }

        serializer = AppointmentSerializer(data=data)
        assert serializer.is_valid()
        appointment = serializer.save()

        assert appointment.doctor_name == 'Dr. Test'
        assert appointment.patient.id == self.patient.id

    def test_serializer_with_missing_required_fields(self):
        """Test serializer validation with missing required fields."""
        data = {
            'doctor_name': 'Dr. Test',
            # Missing patient, date, time
        }

        serializer = AppointmentSerializer(data=data)
        assert not serializer.is_valid()
        assert 'patient' in serializer.errors
        assert 'date' in serializer.errors
        assert 'time' in serializer.errors

    def test_serializer_with_invalid_status(self):
        """Test serializer with invalid status choice."""
        data = {
            'patient': self.patient.id,
            'doctor_name': 'Dr. Test',
            'date': '2025-12-01',
            'time': '10:00:00',
            'status': 'InvalidStatus',
            'notes': 'Test'
        }

        serializer = AppointmentSerializer(data=data)
        assert not serializer.is_valid()
        assert 'status' in serializer.errors

    def test_serializer_read_only_fields(self):
        """Test that id, created_at, updated_at are read-only."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Original',
            date='2025-12-01',
            time='10:00:00',
            status='Scheduled',
            notes='Original notes'
        )

        # Try to update
        data = {
            'patient': self.patient.id,
            'doctor_name': 'Dr. Updated',
            'date': '2025-12-01',
            'time': '11:00:00',
            'status': 'Completed',
            'notes': 'Updated notes'
        }

        serializer = AppointmentSerializer(appointment, data=data)
        assert serializer.is_valid()
        updated_appointment = serializer.save()

        # Verify id didn't change
        assert updated_appointment.id == appointment.id
        assert updated_appointment.doctor_name == 'Dr. Updated'

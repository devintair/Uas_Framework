import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from api.models import Patient, Appointment
from datetime import date, time


@pytest.mark.django_db
class TestAppointmentCRUD:
    """Integration tests for Appointment CRUD operations."""

    def setup_method(self):
        """Set up test client, authenticated user, and test patient."""
        self.client = APIClient()

        # Create a test user and token
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.token = Token.objects.create(user=self.user)

        # Set authentication header
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')

        # Create a test patient
        self.patient = Patient.objects.create(
            name='Test Patient',
            birth_date='1990-01-01',
            gender='Male',
            phone='+1234567890',
            address='Test Address'
        )

        self.appointments_url = '/api/appointments/'

    def test_create_appointment(self):
        """Test creating a new appointment."""
        data = {
            'patient': str(self.patient.id),
            'doctor_name': 'Dr. Smith',
            'date': '2025-12-25',
            'time': '10:30:00',
            'status': 'Scheduled',
            'notes': 'Annual check-up'
        }

        response = self.client.post(self.appointments_url, data, format='json')

        assert response.status_code == status.HTTP_201_CREATED
        assert 'code' in response.data
        assert response.data['code'] == 201
        assert response.data['data']['doctor_name'] == 'Dr. Smith'
        assert response.data['data']['status'] == 'Scheduled'

    def test_list_appointments(self):
        """Test listing all appointments."""
        # Create some test appointments
        Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Johnson',
            date='2025-11-25',
            time='09:00:00',
            status='Scheduled',
            notes='Consultation'
        )
        Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Brown',
            date='2025-12-01',
            time='14:00:00',
            status='Scheduled',
            notes='Follow-up'
        )

        response = self.client.get(self.appointments_url)

        assert response.status_code == status.HTTP_200_OK
        assert 'code' in response.data
        assert response.data['code'] == 200
        assert isinstance(response.data['data'], list)
        assert len(response.data['data']) == 2

    def test_retrieve_appointment(self):
        """Test retrieving a single appointment."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Williams',
            date='2025-11-30',
            time='11:00:00',
            status='Scheduled',
            notes='Regular check-up'
        )

        url = f'{self.appointments_url}{appointment.id}/'
        response = self.client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['data']['doctor_name'] == 'Dr. Williams'
        assert response.data['data']['status'] == 'Scheduled'

    def test_update_appointment(self):
        """Test updating an appointment."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Davis',
            date='2025-12-10',
            time='15:00:00',
            status='Scheduled',
            notes='Initial appointment'
        )

        updated_data = {
            'patient': str(self.patient.id),
            'doctor_name': 'Dr. Davis',
            'date': '2025-12-10',
            'time': '16:00:00',
            'status': 'Completed',
            'notes': 'Appointment completed successfully'
        }

        url = f'{self.appointments_url}{appointment.id}/'
        response = self.client.put(url, updated_data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['data']['time'] == '16:00:00'
        assert response.data['data']['status'] == 'Completed'

    def test_delete_appointment(self):
        """Test deleting an appointment."""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor_name='Dr. Miller',
            date='2025-12-15',
            time='13:00:00',
            status='Scheduled',
            notes='To be cancelled'
        )

        url = f'{self.appointments_url}{appointment.id}/'
        response = self.client.delete(url)

        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Verify appointment was deleted
        assert not Appointment.objects.filter(id=appointment.id).exists()

    def test_unauthorized_access(self):
        """Test that unauthenticated requests are rejected."""
        # Remove authentication
        self.client.credentials()

        response = self.client.get(self.appointments_url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_create_appointment_with_invalid_patient(self):
        """Test creating an appointment with a non-existent patient ID."""
        data = {
            'patient': '00000000-0000-0000-0000-000000000000',
            'doctor_name': 'Dr. Test',
            'date': '2025-12-20',
            'time': '10:00:00',
            'status': 'Scheduled',
            'notes': 'Test'
        }

        response = self.client.post(self.appointments_url, data, format='json')

        # Should fail because patient doesn't exist
        assert response.status_code == status.HTTP_400_BAD_REQUEST

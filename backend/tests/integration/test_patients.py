import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from api.models import Patient
import uuid


@pytest.mark.django_db
class TestPatientCRUD:
    """Integration tests for Patient CRUD operations."""

    def setup_method(self):
        """Set up test client and authenticated user."""
        self.client = APIClient()

        # Create a test user and token
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.token = Token.objects.create(user=self.user)

        # Set authentication header
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')

        self.patients_url = '/api/patients/'

    def test_create_patient(self):
        """Test creating a new patient."""
        data = {
            'name': 'John Doe',
            'birth_date': '1990-01-15',
            'gender': 'Male',
            'phone': '+1234567890',
            'address': '123 Main St'
        }

        response = self.client.post(self.patients_url, data, format='json')

        assert response.status_code == status.HTTP_201_CREATED
        assert 'code' in response.data
        assert response.data['code'] == 201
        assert response.data['data']['name'] == 'John Doe'
        assert response.data['data']['phone'] == '+1234567890'

    def test_list_patients(self):
        """Test listing all patients."""
        # Create some test patients
        Patient.objects.create(
            name='Patient 1',
            birth_date='1990-01-01',
            gender='Male',
            phone='+1111111111',
            address='Address 1'
        )
        Patient.objects.create(
            name='Patient 2',
            birth_date='1995-05-05',
            gender='Female',
            phone='+2222222222',
            address='Address 2'
        )

        response = self.client.get(self.patients_url)

        assert response.status_code == status.HTTP_200_OK
        assert 'code' in response.data
        assert response.data['code'] == 200
        assert isinstance(response.data['data'], list)
        assert len(response.data['data']) == 2

    def test_retrieve_patient(self):
        """Test retrieving a single patient."""
        patient = Patient.objects.create(
            name='Jane Smith',
            birth_date='1985-03-20',
            gender='Female',
            phone='+3333333333',
            address='456 Oak Ave'
        )

        url = f'{self.patients_url}{patient.id}/'
        response = self.client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['data']['name'] == 'Jane Smith'
        assert response.data['data']['phone'] == '+3333333333'

    def test_update_patient(self):
        """Test updating a patient."""
        patient = Patient.objects.create(
            name='Bob Johnson',
            birth_date='1980-07-10',
            gender='Male',
            phone='+4444444444',
            address='789 Elm St'
        )

        updated_data = {
            'name': 'Robert Johnson',
            'birth_date': '1980-07-10',
            'gender': 'Male',
            'phone': '+4444444444',
            'address': '789 Elm Street, Apt 5'
        }

        url = f'{self.patients_url}{patient.id}/'
        response = self.client.put(url, updated_data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['data']['name'] == 'Robert Johnson'
        assert response.data['data']['address'] == '789 Elm Street, Apt 5'

    def test_delete_patient(self):
        """Test deleting a patient."""
        patient = Patient.objects.create(
            name='Alice Brown',
            birth_date='1992-12-25',
            gender='Female',
            phone='+5555555555',
            address='321 Pine Rd'
        )

        url = f'{self.patients_url}{patient.id}/'
        response = self.client.delete(url)

        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Verify patient was deleted
        assert not Patient.objects.filter(id=patient.id).exists()

    def test_unauthorized_access(self):
        """Test that unauthenticated requests are rejected."""
        # Remove authentication
        self.client.credentials()

        response = self.client.get(self.patients_url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

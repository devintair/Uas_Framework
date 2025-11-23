import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status


@pytest.mark.django_db
class TestAuthentication:
    """Test cases for authentication endpoints."""

    def setup_method(self):
        """Set up test client and test user."""
        self.client = APIClient()
        self.login_url = '/api/auth/login/'

        # Create a test user
        self.username = 'testuser'
        self.password = 'testpass123'
        self.user = User.objects.create_user(
            username=self.username,
            password=self.password
        )

    def test_successful_login(self):
        """Test successful login with valid credentials."""
        data = {
            'username': self.username,
            'password': self.password
        }

        response = self.client.post(self.login_url, data, format='json')

        # Check response status
        assert response.status_code == status.HTTP_200_OK

        # Check response structure
        assert 'code' in response.data
        assert 'status' in response.data
        assert 'data' in response.data

        # Check response values
        assert response.data['code'] == 200
        assert response.data['status'] == 'OK'
        assert 'token' in response.data['data']
        assert response.data['data']['token'] is not None

    def test_failed_login_invalid_credentials(self):
        """Test login failure with invalid credentials."""
        data = {
            'username': self.username,
            'password': 'wrongpassword'
        }

        response = self.client.post(self.login_url, data, format='json')

        # Check response status
        assert response.status_code == status.HTTP_400_BAD_REQUEST

        # Check response structure
        assert 'code' in response.data
        assert 'status' in response.data
        assert 'data' in response.data

        # Check error format
        assert response.data['code'] == 400
        assert response.data['status'] == 'BAD REQUEST'
        assert 'error' in response.data['data']
        assert isinstance(response.data['data']['error'], list)

    def test_failed_login_missing_username(self):
        """Test login failure with missing username."""
        data = {
            'password': self.password
        }

        response = self.client.post(self.login_url, data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'error' in response.data['data']

    def test_failed_login_missing_password(self):
        """Test login failure with missing password."""
        data = {
            'username': self.username
        }

        response = self.client.post(self.login_url, data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'error' in response.data['data']

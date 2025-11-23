# Clinic Appointment System API

A RESTful API backend for managing clinic appointments, built with Django and Django REST Framework.

## Overview

This project provides a secure, fully-featured API for:
- **User Authentication**: Token-based authentication for clinic staff
- **Patient Management**: Complete CRUD operations for patient records
- **Appointment Scheduling**: Schedule, view, update, and cancel appointments

## Features

- ✅ **RESTful API Design**: Clean, intuitive endpoints following REST principles
- ✅ **Token Authentication**: Secure token-based authentication
- ✅ **Standardized Responses**: Consistent JSON response format across all endpoints
- ✅ **Comprehensive Tests**: Full unit and integration test coverage
- ✅ **API Documentation**: Auto-generated OpenAPI/Swagger documentation
- ✅ **CORS Support**: Configured for cross-origin requests
- ✅ **Database Models**: Patient and Appointment models with proper relationships

## Technology Stack

- **Framework**: Django 5.1.3
- **API Framework**: Django REST Framework 3.15.2
- **Authentication**: Token-based (DRF authtoken)
- **Database**: SQLite (development), PostgreSQL-ready
- **Testing**: pytest, pytest-django
- **API Documentation**: drf-spectacular (OpenAPI 3.0)
- **Additional**: django-cors-headers, django-filter

## Quick Start

See [quickstart.md](../specs/001-clinic-appointment-api/quickstart.md) for detailed setup instructions.

### Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Run tests
pytest
```

## API Endpoints

### Authentication
- `POST /api/auth/login/` - Login and receive authentication token

### Patients
- `GET /api/patients/` - List all patients
- `POST /api/patients/` - Create a new patient
- `GET /api/patients/{id}/` - Get patient details
- `PUT /api/patients/{id}/` - Update patient
- `DELETE /api/patients/{id}/` - Delete patient

### Appointments
- `GET /api/appointments/` - List all appointments
- `POST /api/appointments/` - Schedule a new appointment
- `GET /api/appointments/{id}/` - Get appointment details
- `PUT /api/appointments/{id}/` - Update appointment
- `DELETE /api/appointments/{id}/` - Cancel appointment

## Response Format

All API responses follow this standardized format:

**Success:**
```json
{
  "code": 200,
  "status": "OK",
  "data": { /* response data */ }
}
```

**Error:**
```json
{
  "code": 400,
  "status": "BAD REQUEST",
  "data": {
    "error": ["Error message"]
  }
}
```

## Documentation

- **API Documentation**: Available at `/api/schema/swagger-ui/` when server is running
- **Project Specification**: See [spec.md](../specs/001-clinic-appointment-api/spec.md)
- **Implementation Plan**: See [plan.md](../specs/001-clinic-appointment-api/plan.md)
- **Task List**: See [tasks.md](../specs/001-clinic-appointment-api/tasks.md)

## Project Structure

```
backend/
├── api/                    # Main application
│   ├── models/            # Database models
│   ├── serializers/       # DRF serializers
│   ├── views/             # API views
│   ├── utils/             # Utilities (response, renderers, exceptions)
│   └── urls.py            # API URL routing
├── project/               # Django project settings
│   ├── settings.py        # Configuration
│   └── urls.py            # Root URL routing
├── tests/                 # Test suite
│   ├── unit/             # Unit tests
│   └── integration/      # Integration tests
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## Testing

Run all tests:
```bash
pytest
```

Run specific test suites:
```bash
pytest tests/unit/          # Unit tests only
pytest tests/integration/   # Integration tests only
pytest -v                   # Verbose output
```

## Development

### Code Quality
- **Linting**: Configured with flake8
- **Formatting**: Configured with black
- **Line Length**: 100 characters

### Database Migrations
```bash
python manage.py makemigrations  # Create migrations
python manage.py migrate         # Apply migrations
```

## License

This project is part of a clinic management system demonstration.

## Contact

For questions or issues, please refer to the project documentation.

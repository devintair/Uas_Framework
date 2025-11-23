from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from api.models import Patient
from api.serializers import PatientSerializer
from api.utils.response import success_response


class PatientViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Patient CRUD operations.

    Provides:
    - list: GET /api/patients/
    - create: POST /api/patients/
    - retrieve: GET /api/patients/{id}/
    - update: PUT /api/patients/{id}/
    - partial_update: PATCH /api/patients/{id}/
    - destroy: DELETE /api/patients/{id}/
    """
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        """List all patients with standardized response."""
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response(
            success_response(serializer.data, status.HTTP_200_OK),
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        """Create a patient with standardized response."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            success_response(serializer.data, status.HTTP_201_CREATED),
            status=status.HTTP_201_CREATED
        )

    def retrieve(self, request, *args, **kwargs):
        """Retrieve a patient with standardized response."""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(
            success_response(serializer.data, status.HTTP_200_OK),
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        """Update a patient with standardized response."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(
            success_response(serializer.data, status.HTTP_200_OK),
            status=status.HTTP_200_OK
        )

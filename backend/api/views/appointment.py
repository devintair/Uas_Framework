from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from api.models import Appointment
from api.serializers import AppointmentSerializer
from api.utils.response import success_response


class AppointmentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Appointment CRUD operations.

    Provides:
    - list: GET /api/appointments/
    - create: POST /api/appointments/
    - retrieve: GET /api/appointments/{id}/
    - update: PUT /api/appointments/{id}/
    - partial_update: PATCH /api/appointments/{id}/
    - destroy: DELETE /api/appointments/{id}/
    """
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        """List all appointments with standardized response."""
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response(
            success_response(serializer.data, status.HTTP_200_OK),
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        """Create an appointment with standardized response."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            success_response(serializer.data, status.HTTP_201_CREATED),
            status=status.HTTP_201_CREATED
        )

    def retrieve(self, request, *args, **kwargs):
        """Retrieve an appointment with standardized response."""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(
            success_response(serializer.data, status.HTTP_200_OK),
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        """Update an appointment with standardized response."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(
            success_response(serializer.data, status.HTTP_200_OK),
            status=status.HTTP_200_OK
        )

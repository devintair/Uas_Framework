from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import LoginView, PatientViewSet, AppointmentViewSet

# Create a router for ViewSets
router = DefaultRouter()

# Register ViewSets
router.register(r'patients', PatientViewSet, basename='patient')
router.register(r'appointments', AppointmentViewSet, basename='appointment')

urlpatterns = [
    # Authentication endpoints
    path('auth/login/', LoginView.as_view(), name='login'),
    # Router URLs
    path('', include(router.urls)),
]

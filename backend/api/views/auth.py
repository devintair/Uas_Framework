from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, serializers
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate
from drf_spectacular.utils import extend_schema, OpenApiExample
from api.utils.response import success_response, error_response


class LoginSerializer(serializers.Serializer):
    """Serializer for login request."""
    username = serializers.CharField(required=True, help_text="Username for authentication")
    password = serializers.CharField(
        required=True,
        write_only=True,
        style={'input_type': 'password'},
        help_text="Password for authentication"
    )


class TokenResponseSerializer(serializers.Serializer):
    """Serializer for token response."""
    code = serializers.IntegerField()
    status = serializers.CharField()
    data = serializers.DictField(child=serializers.CharField())


class LoginView(APIView):
    """
    Custom login view that returns token in standardized format.
    """
    permission_classes = [AllowAny]

    @extend_schema(
        request=LoginSerializer,
        responses={
            200: TokenResponseSerializer,
            400: TokenResponseSerializer,
        },
        examples=[
            OpenApiExample(
                'Login Request',
                value={
                    'username': 'admin',
                    'password': 'admin123'
                },
                request_only=True,
            ),
            OpenApiExample(
                'Success Response',
                value={
                    'code': 200,
                    'status': 'OK',
                    'data': {
                        'token': 'a1b2c3d4e5f6g7h8i9j0'
                    }
                },
                response_only=True,
                status_codes=['200'],
            ),
            OpenApiExample(
                'Error Response',
                value={
                    'code': 400,
                    'status': 'BAD REQUEST',
                    'data': {
                        'error': ['Invalid username or password']
                    }
                },
                response_only=True,
                status_codes=['400'],
            ),
        ],
        description="Authenticate user and return authentication token"
    )
    def post(self, request):
        """
        Authenticate user and return token.

        Expected payload:
        {
            "username": "string",
            "password": "string"
        }
        """
        username = request.data.get('username')
        password = request.data.get('password')

        # Validate required fields
        if not username or not password:
            return Response(
                error_response(
                    'Username and password are required',
                    status.HTTP_400_BAD_REQUEST
                ),
                status=status.HTTP_400_BAD_REQUEST
            )

        # Authenticate user
        user = authenticate(username=username, password=password)

        if user is not None:
            # Get or create token
            token, created = Token.objects.get_or_create(user=user)

            # Return success response with token
            return Response(
                success_response(
                    {'token': token.key},
                    status.HTTP_200_OK
                ),
                status=status.HTTP_200_OK
            )
        else:
            # Authentication failed
            return Response(
                error_response(
                    'Invalid username or password',
                    status.HTTP_400_BAD_REQUEST
                ),
                status=status.HTTP_400_BAD_REQUEST
            )

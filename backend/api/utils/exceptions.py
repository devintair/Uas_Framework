from rest_framework.views import exception_handler
from rest_framework import status
from .response import error_response


def custom_exception_handler(exc, context):
    """
    Custom exception handler to return errors in standardized format.
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)

    if response is not None:
        # Get the status code
        status_code = response.status_code

        # Check if response data is already in standardized format
        if isinstance(response.data, dict) and 'code' in response.data:
            return response

        # Convert DRF error format to standardized format
        errors = response.data

        # Handle different error structures
        if isinstance(errors, dict):
            if 'detail' in errors:
                # Single error message
                error_data = error_response(errors['detail'], status_code)
            else:
                # Field-specific errors
                error_data = error_response(errors, status_code)
        elif isinstance(errors, list):
            error_data = error_response(errors, status_code)
        else:
            error_data = error_response(str(errors), status_code)

        response.data = error_data

    return response

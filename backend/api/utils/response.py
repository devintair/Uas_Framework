from rest_framework import status as http_status


def success_response(data, status=http_status.HTTP_200_OK):
    """
    Create a standardized success response.
    
    Args:
        data: The response data
        status: HTTP status code (default: 200)
        
    Returns:
        dict: Standardized response format
    """
    status_text = {
        200: 'OK',
        201: 'CREATED',
        204: 'NO CONTENT',
    }.get(status, 'OK')
    
    return {
        'code': status,
        'status': status_text,
        'data': data
    }


def error_response(errors, status=http_status.HTTP_400_BAD_REQUEST):
    """
    Create a standardized error response.
    
    Args:
        errors: Error message(s) - can be string, list, or dict
        status: HTTP status code (default: 400)
        
    Returns:
        dict: Standardized error response format
    """
    status_text = {
        400: 'BAD REQUEST',
        401: 'UNAUTHORIZED',
        403: 'FORBIDDEN',
        404: 'NOT FOUND',
        500: 'INTERNAL SERVER ERROR',
    }.get(status, 'ERROR')
    
    # Normalize errors to list format
    if isinstance(errors, str):
        error_list = [errors]
    elif isinstance(errors, dict):
        error_list = []
        for field, messages in errors.items():
            if isinstance(messages, list):
                error_list.extend([f"{field}: {msg}" for msg in messages])
            else:
                error_list.append(f"{field}: {messages}")
    elif isinstance(errors, list):
        error_list = errors
    else:
        error_list = [str(errors)]
    
    return {
        'code': status,
        'status': status_text,
        'data': {
            'error': error_list
        }
    }

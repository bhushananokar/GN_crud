from rest_framework.response import Response
from rest_framework import status

def success_response(data=None, message=None, status_code=status.HTTP_200_OK):
    if message and not data:
        # For POST/PUT/DELETE - only success and message
        response_data = {
            'success': True,
            'message': message
        }
    else:
        # For GET - success and data
        response_data = {
            'success': True,
            'data': data
        }
    return Response(response_data, status=status_code)

def error_response(message="An error occurred", errors=None, status_code=status.HTTP_400_BAD_REQUEST):
    response_data = {
        'success': False,
        'message': message
    }
    if errors:
        response_data['errors'] = errors
    return Response(response_data, status=status_code)
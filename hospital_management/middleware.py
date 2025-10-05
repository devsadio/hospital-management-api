from django.http import JsonResponse
from rest_framework.views import exception_handler
from rest_framework import status

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    
    if response is not None:
        error_details = response.data
        
        # Formatage des erreurs de validation
        if hasattr(exc, 'detail'):
            if isinstance(exc.detail, dict):
                error_details = exc.detail
            elif isinstance(exc.detail, list):
                error_details = {"detail": exc.detail}
            else:
                error_details = {"detail": str(exc.detail)}
        
        custom_response_data = {
            "status": False,
            "message": "VALIDATION_ERROR" if response.status_code == 400 else "REQUEST_FAILED",
            "data": None,
            "error": error_details
        }
        
        response.data = custom_response_data
    
    return response
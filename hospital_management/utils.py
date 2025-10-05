from rest_framework.response import Response
from rest_framework import status

class StandardResponse:
    @staticmethod
    def success(message, data=None, status_code=status.HTTP_200_OK):
        return Response({
            "status": True,
            "message": message,
            "data": data,
            "error": None
        }, status=status_code)
    
    @staticmethod
    def error(message, error_details=None, status_code=status.HTTP_400_BAD_REQUEST):
        return Response({
            "status": False,
            "message": message,
            "data": None,
            "error": error_details
        }, status=status_code)
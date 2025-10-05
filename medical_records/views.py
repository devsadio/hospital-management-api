from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from hospital_management.utils import StandardResponse
from .models import MedicalRecord
from .serializers import MedicalRecordSerializer

class MedicalRecordViewSet(viewsets.ModelViewSet):
    queryset = MedicalRecord.objects.all()
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            medical_record = serializer.save()
            return StandardResponse.success(
                "MEDICAL_RECORD_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "MEDICAL_RECORD_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "MEDICAL_RECORDS_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            medical_record = self.get_object()
            serializer = self.get_serializer(medical_record)
            return StandardResponse.success(
                "MEDICAL_RECORD_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except MedicalRecord.DoesNotExist:
            return StandardResponse.error(
                "MEDICAL_RECORD_NOT_FOUND",
                {"detail": "Medical record not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            medical_record = self.get_object()
            serializer = self.get_serializer(medical_record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "MEDICAL_RECORD_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "MEDICAL_RECORD_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except MedicalRecord.DoesNotExist:
            return StandardResponse.error(
                "MEDICAL_RECORD_NOT_FOUND",
                {"detail": "Medical record not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            medical_record = self.get_object()
            medical_record.delete()
            return StandardResponse.success(
                "MEDICAL_RECORD_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except MedicalRecord.DoesNotExist:
            return StandardResponse.error(
                "MEDICAL_RECORD_NOT_FOUND",
                {"detail": "Medical record not found"},
                status.HTTP_404_NOT_FOUND
            )
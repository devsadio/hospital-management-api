from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from hospital_management.utils import StandardResponse
from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            appointment = serializer.save()
            return StandardResponse.success(
                "APPOINTMENT_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "APPOINTMENT_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "APPOINTMENTS_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            appointment = self.get_object()
            serializer = self.get_serializer(appointment)
            return StandardResponse.success(
                "APPOINTMENT_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except Appointment.DoesNotExist:
            return StandardResponse.error(
                "APPOINTMENT_NOT_FOUND",
                {"detail": "Appointment not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            appointment = self.get_object()
            serializer = self.get_serializer(appointment, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "APPOINTMENT_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "APPOINTMENT_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except Appointment.DoesNotExist:
            return StandardResponse.error(
                "APPOINTMENT_NOT_FOUND",
                {"detail": "Appointment not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            appointment = self.get_object()
            appointment.delete()
            return StandardResponse.success(
                "APPOINTMENT_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except Appointment.DoesNotExist:
            return StandardResponse.error(
                "APPOINTMENT_NOT_FOUND",
                {"detail": "Appointment not found"},
                status.HTTP_404_NOT_FOUND
            )
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from hospital_management.utils import StandardResponse
from users.permissions import IsAdminUser
from .models import Department
from .serializers import DepartmentSerializer

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    
    def get_permissions(self):
        """
        Seuls les admins peuvent créer/modifier/supprimer les départements
        """
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        elif self.action in ['list', 'retrieve']:
            permission_classes = [IsAuthenticated]  # Tout le monde peut voir les départements
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            department = serializer.save()
            return StandardResponse.success(
                "DEPARTMENT_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "DEPARTMENT_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "DEPARTMENTS_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            department = self.get_object()
            serializer = self.get_serializer(department)
            return StandardResponse.success(
                "DEPARTMENT_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except Department.DoesNotExist:
            return StandardResponse.error(
                "DEPARTMENT_NOT_FOUND",
                {"detail": "Department not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            department = self.get_object()
            serializer = self.get_serializer(department, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "DEPARTMENT_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "DEPARTMENT_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except Department.DoesNotExist:
            return StandardResponse.error(
                "DEPARTMENT_NOT_FOUND",
                {"detail": "Department not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            department = self.get_object()
            department.delete()
            return StandardResponse.success(
                "DEPARTMENT_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except Department.DoesNotExist:
            return StandardResponse.error(
                "DEPARTMENT_NOT_FOUND",
                {"detail": "Department not found"},
                status.HTTP_404_NOT_FOUND
            )
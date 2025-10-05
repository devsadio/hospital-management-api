from rest_framework import viewsets, generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import action
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from hospital_management.utils import StandardResponse
from .models import User, Patient, Doctor, Staff
from .serializers import UserSerializer, PatientSerializer, DoctorSerializer, StaffSerializer
from .permissions import IsAdminUser, IsDoctorUser, IsStaffUser, IsOwnerOrAdmin, CanViewPatients

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    def get_permissions(self):
        """
        Permissions différentes selon l'action
        """
        if self.action == 'create':
            permission_classes = [IsAdminUser]
        elif self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsOwnerOrAdmin]
        elif self.action == 'list':
            permission_classes = [IsAdminUser]
        elif self.action == 'retrieve':
            permission_classes = [IsOwnerOrAdmin]
        elif self.action == 'me':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    @action(detail=False, methods=['get'], url_path='me')
    def me(self, request):
        """
        Endpoint pour récupérer les informations de l'utilisateur connecté
        """
        user = request.user
        serializer = self.get_serializer(user)
        
        # Ajouter les informations de profil selon le type d'utilisateur
        data = serializer.data
        
        if hasattr(user, 'doctor_profile'):
            doctor_serializer = DoctorSerializer(user.doctor_profile)
            data['profile'] = {
                'type': 'doctor',
                'details': doctor_serializer.data
            }
        elif hasattr(user, 'staff_profile'):
            staff_serializer = StaffSerializer(user.staff_profile)
            data['profile'] = {
                'type': 'staff',
                'details': staff_serializer.data
            }
        else:
            data['profile'] = {
                'type': 'admin' if user.is_admin else 'user',
                'details': None
            }
        
        return StandardResponse.success(
            "USER_PROFILE_RETRIEVED_SUCCESSFULLY",
            data
        )
    
    @action(detail=False, methods=['put'], url_path='update-profile')
    def update_profile(self, request):
        """
        Endpoint pour mettre à jour son propre profil
        """
        user = request.user
        serializer = self.get_serializer(user, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return StandardResponse.success(
                "PROFILE_UPDATED_SUCCESSFULLY",
                serializer.data
            )
        
        return StandardResponse.error(
            "PROFILE_UPDATE_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return StandardResponse.success(
                "USER_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "USER_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "USERS_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            user = self.get_object()
            serializer = self.get_serializer(user)
            return StandardResponse.success(
                "USER_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except User.DoesNotExist:
            return StandardResponse.error(
                "USER_NOT_FOUND",
                {"detail": "User not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            user = self.get_object()
            serializer = self.get_serializer(user, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "USER_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "USER_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except User.DoesNotExist:
            return StandardResponse.error(
                "USER_NOT_FOUND",
                {"detail": "User not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            user = self.get_object()
            user.delete()
            return StandardResponse.success(
                "USER_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except User.DoesNotExist:
            return StandardResponse.error(
                "USER_NOT_FOUND",
                {"detail": "User not found"},
                status.HTTP_404_NOT_FOUND
            )

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    
    def get_permissions(self):
        """
        Seuls les admins, docteurs et staff médical peuvent gérer les patients
        """
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [CanViewPatients]
        elif self.action in ['list', 'retrieve']:
            permission_classes = [CanViewPatients]
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            patient = serializer.save()
            return StandardResponse.success(
                "PATIENT_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "PATIENT_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "PATIENTS_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            patient = self.get_object()
            serializer = self.get_serializer(patient)
            return StandardResponse.success(
                "PATIENT_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except Patient.DoesNotExist:
            return StandardResponse.error(
                "PATIENT_NOT_FOUND",
                {"detail": "Patient not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            patient = self.get_object()
            serializer = self.get_serializer(patient, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "PATIENT_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "PATIENT_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except Patient.DoesNotExist:
            return StandardResponse.error(
                "PATIENT_NOT_FOUND",
                {"detail": "Patient not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            patient = self.get_object()
            patient.delete()
            return StandardResponse.success(
                "PATIENT_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except Patient.DoesNotExist:
            return StandardResponse.error(
                "PATIENT_NOT_FOUND",
                {"detail": "Patient not found"},
                status.HTTP_404_NOT_FOUND
            )

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    
    def get_permissions(self):
        """
        Seuls les admins peuvent gérer les profils docteurs
        """
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        elif self.action in ['list', 'retrieve']:
            permission_classes = [IsAuthenticated]  # Tout le monde peut voir la liste des docteurs
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            doctor = serializer.save()
            return StandardResponse.success(
                "DOCTOR_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "DOCTOR_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "DOCTORS_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            doctor = self.get_object()
            serializer = self.get_serializer(doctor)
            return StandardResponse.success(
                "DOCTOR_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except Doctor.DoesNotExist:
            return StandardResponse.error(
                "DOCTOR_NOT_FOUND",
                {"detail": "Doctor not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            doctor = self.get_object()
            serializer = self.get_serializer(doctor, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "DOCTOR_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "DOCTOR_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except Doctor.DoesNotExist:
            return StandardResponse.error(
                "DOCTOR_NOT_FOUND",
                {"detail": "Doctor not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            doctor = self.get_object()
            doctor.delete()
            return StandardResponse.success(
                "DOCTOR_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except Doctor.DoesNotExist:
            return StandardResponse.error(
                "DOCTOR_NOT_FOUND",
                {"detail": "Doctor not found"},
                status.HTTP_404_NOT_FOUND
            )

class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.all()
    serializer_class = StaffSerializer
    
    def get_permissions(self):
        """
        Seuls les admins peuvent gérer les profils staff
        """
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        elif self.action in ['list', 'retrieve']:
            permission_classes = [IsAdminUser]  # Seuls les admins peuvent voir le staff
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            staff = serializer.save()
            return StandardResponse.success(
                "STAFF_CREATED_SUCCESSFULLY",
                serializer.data,
                status.HTTP_201_CREATED
            )
        return StandardResponse.error(
            "STAFF_CREATION_FAILED",
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return StandardResponse.success(
            "STAFF_RETRIEVED_SUCCESSFULLY",
            serializer.data
        )
    
    def retrieve(self, request, pk=None):
        try:
            staff = self.get_object()
            serializer = self.get_serializer(staff)
            return StandardResponse.success(
                "STAFF_RETRIEVED_SUCCESSFULLY",
                serializer.data
            )
        except Staff.DoesNotExist:
            return StandardResponse.error(
                "STAFF_NOT_FOUND",
                {"detail": "Staff not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def update(self, request, pk=None):
        try:
            staff = self.get_object()
            serializer = self.get_serializer(staff, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return StandardResponse.success(
                    "STAFF_UPDATED_SUCCESSFULLY",
                    serializer.data
                )
            return StandardResponse.error(
                "STAFF_UPDATE_FAILED",
                serializer.errors,
                status.HTTP_400_BAD_REQUEST
            )
        except Staff.DoesNotExist:
            return StandardResponse.error(
                "STAFF_NOT_FOUND",
                {"detail": "Staff not found"},
                status.HTTP_404_NOT_FOUND
            )
    
    def destroy(self, request, pk=None):
        try:
            staff = self.get_object()
            staff.delete()
            return StandardResponse.success(
                "STAFF_DELETED_SUCCESSFULLY",
                None,
                status.HTTP_204_NO_CONTENT
            )
        except Staff.DoesNotExist:
            return StandardResponse.error(
                "STAFF_NOT_FOUND",
                {"detail": "Staff not found"},
                status.HTTP_404_NOT_FOUND
            )


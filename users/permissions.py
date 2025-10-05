from rest_framework.permissions import BasePermission

class IsAdminUser(BasePermission):
    """
    Permission pour les administrateurs uniquement
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_admin

class IsDoctorUser(BasePermission):
    """
    Permission pour les docteurs
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and hasattr(request.user, 'doctor_profile')

class IsStaffUser(BasePermission):
    """
    Permission pour le personnel
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and hasattr(request.user, 'staff_profile')

class IsOwnerOrAdmin(BasePermission):
    """
    Permission pour le propriétaire du profil ou un admin
    """
    def has_object_permission(self, request, view, obj):
        # Admin peut tout voir
        if request.user.is_admin:
            return True
        
        # Pour les modèles avec un champ user
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        # Pour le modèle User directement
        return obj == request.user

class CanViewPatients(BasePermission):
    """
    Permission pour voir les patients (doctors et staff médical)
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Admin peut tout
        if request.user.is_admin:
            return True
        
        # Docteurs peuvent voir les patients
        if hasattr(request.user, 'doctor_profile'):
            return True
        
        # Staff médical peut voir les patients
        if hasattr(request.user, 'staff_profile'):
            medical_roles = ['nurse', 'lab_technician', 'receptionist']
            return request.user.staff_profile.role.lower() in medical_roles
        
        return False
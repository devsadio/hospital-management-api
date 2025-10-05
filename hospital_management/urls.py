from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.auth_urls')),                        # api/auth/login/, api/auth/register/
    path('api/accounts/', include('users.user_urls')),                    # api/accounts/ pour les utilisateurs
    path('api/patients/', include('users.patient_urls')),                 # api/patients/
    path('api/doctors/', include('users.doctor_urls')),                   # api/doctors/
    path('api/staff/', include('users.staff_urls')),                      # api/staff/
    path('api/departments/', include('structure.department_urls')),       # api/departments/
    path('api/appointments/', include('appointments.appointment_urls')),  # api/appointments/
    path('api/records/', include('medical_records.record_urls')),         # api/records/
]
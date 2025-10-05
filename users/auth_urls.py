from django.urls import path
from . import auth_views

urlpatterns = [
    path('register/', auth_views.register, name='register'),
    path('login/', auth_views.login, name='login'),
    path('logout/', auth_views.logout, name='logout'),
    path('refresh/', auth_views.refresh_token, name='refresh_token'),
    path('verify/', auth_views.verify_token, name='verify_token'),
]
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from django.contrib.auth import authenticate
from hospital_management.utils import StandardResponse
from .serializers import UserSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return StandardResponse.success(
            "USER_REGISTERED_SUCCESSFULLY",
            {
                'user': serializer.data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        )
    return StandardResponse.error(
        "REGISTRATION_FAILED",
        serializer.errors
    )

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')
    
    if email and password:
        user = authenticate(email=email, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            serializer = UserSerializer(user)
            
            # Ajouter les informations de rôle
            user_data = serializer.data
            user_data['role'] = 'admin' if user.is_admin else 'user'
            
            if hasattr(user, 'doctor_profile'):
                user_data['role'] = 'doctor'
            elif hasattr(user, 'staff_profile'):
                user_data['role'] = 'staff'
            
            return StandardResponse.success(
                "LOGIN_SUCCESSFUL",
                {
                    'user': user_data,
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            )
        return StandardResponse.error(
            "INVALID_CREDENTIALS",
            {"detail": "Invalid email or password"}
        )
    return StandardResponse.error(
        "MISSING_CREDENTIALS",
        {"detail": "Email and password are required"}
    )

@api_view(['POST'])
@permission_classes([AllowAny])
def refresh_token(request):
    """
    Endpoint pour rafraîchir le token d'accès avec le refresh token
    """
    refresh_token = request.data.get('refresh')
    
    if not refresh_token:
        return StandardResponse.error(
            "REFRESH_TOKEN_REQUIRED",
            {"detail": "Refresh token is required"}
        )
    
    try:
        refresh = RefreshToken(refresh_token)
        new_access_token = str(refresh.access_token)
        
        # Optionnel : générer un nouveau refresh token aussi (rotation)
        if hasattr(refresh, 'rotate'):
            refresh.rotate()
            new_refresh_token = str(refresh)
        else:
            new_refresh_token = refresh_token
        
        return StandardResponse.success(
            "TOKEN_REFRESHED_SUCCESSFULLY",
            {
                'access': new_access_token,
                'refresh': new_refresh_token
            }
        )
        
    except TokenError as e:
        return StandardResponse.error(
            "INVALID_REFRESH_TOKEN",
            {"detail": "Invalid or expired refresh token"}
        )
    except Exception as e:
        return StandardResponse.error(
            "TOKEN_REFRESH_FAILED",
            {"detail": str(e)}
        )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    try:
        refresh_token = request.data.get("refresh")
        if refresh_token:
            token = RefreshToken(refresh_token)
            token.blacklist()
        return StandardResponse.success(
            "LOGOUT_SUCCESSFUL",
            None
        )
    except Exception as e:
        return StandardResponse.error(
            "LOGOUT_FAILED",
            {"detail": str(e)}
        )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_token(request):
    """
    Endpoint pour vérifier si le token est valide
    """
    return StandardResponse.success(
        "TOKEN_VALID",
        {
            "user_id": request.user.id,
            "email": request.user.email,
            "is_authenticated": True
        }
    )
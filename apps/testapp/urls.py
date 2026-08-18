from django.urls import path
from .views import (
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
    logout_view,
    profile_view,
    register_view,
)

urlpatterns = [
    path('register/', register_view, name='user_register'),
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', logout_view, name='user_logout'),
    path('profile/', profile_view, name='user_profile'),
]
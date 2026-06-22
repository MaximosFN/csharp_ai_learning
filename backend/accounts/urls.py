from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', views.UserDetailView.as_view(), name='user-detail'),
    path('me/update/', views.ProfileUpdateView.as_view(), name='user-update'),
    path('check/', views.CheckAuthView.as_view(), name='check-auth'),
    path('leaderboard/', views.LeaderboardView.as_view(), name='leaderboard'),
]

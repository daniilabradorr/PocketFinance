from django.contrib.auth import views as auth_views
from django.urls import path
from .views import RegisterView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

app_name = "users"

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/",
        auth_views.LoginView.as_view(template_name="users/login.html"),
        name="login"
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    #ahora el jwt
    path("jwt/token/", TokenObtainPairView.as_view(), name="jwt-token"),
    path("jwt/refresh/", TokenRefreshView.as_view(), name="jwt-refresh"),
]

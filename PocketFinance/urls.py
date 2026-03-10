from django.contrib import admin
from django.urls import include, path
from .views import HomeView

app_name = "core"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(),name="home"),
    path("users/", include("users.urls")),
    path("expenses/", include("extense.urls")),
]

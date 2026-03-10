from django.urls import path
from .views import (
    CategoryListCreateAPI, 
    CategoryDetailAPI,
    ExpenseListCreateAPI, 
    ExpenseDetailAPI
)

app_name = "expenses"

urlpatterns = [
    path("categories/", CategoryListCreateAPI.as_view(), name="category-list"),
    path("categories/<int:pk>/", CategoryDetailAPI.as_view(), name="category-detail"),

    path("api/", ExpenseListCreateAPI.as_view(), name="expense-list"),
    path("api/<int:pk>/", ExpenseDetailAPI.as_view(), name="expense-detail"),
]
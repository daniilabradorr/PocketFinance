from rest_framework import serializers
from .models import Extense, CategoryExtense


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Extense
        fields = ['id', 'category', 'amount', 'created_at']
        read_only_fields = ['id', 'created_at', 'edited_at']

class CategoryExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryExtense
        fields = "__all__"
        read_only_fields = ['id', 'created_at', 'user']
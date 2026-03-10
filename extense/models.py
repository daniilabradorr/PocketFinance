from django.conf import settings
from django.utils import timezone

from django.db import models

# Create your models here.
class Extense(models.Model):
    user = models.ForeignKey("users.CustomUser", on_delete=models.CASCADE)
    concept = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category= models.ForeignKey("CategoryExtense", on_delete=models.SET_NULL, null=True, blank=False)
    date = models.DateField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    edited_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.concept} - {self.amount}"

class CategoryExtense(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return f"{self.name}"
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from users.models import CustomUser

#formulario de registro
class CustomerUserRegistrationForm(UserCreationForm):
    monthly_savings_goal = forms.CharField(max_length=100, required=False)

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ("username", "email", "monthly_savings_goal")
        labels = {
            'monthly_savings_goal': '¿Cuánto quieres ahorrar al mes?',
        }

#formulario de login el que otorga django por defecto
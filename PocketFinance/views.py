from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.urls import reverse_lazy

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "core/home.html"
    # Si el usuario no está logueado, lo manda al login
    login_url = reverse_lazy("users:login")
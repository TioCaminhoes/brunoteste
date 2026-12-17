from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from users.forms import CustomUserForm

class SignUpView(CreateView):
    form_class = CustomUserForm
    template_name = 'cadastro.html'
    success_url = reverse_lazy('login')
    context_object_name = 'form'

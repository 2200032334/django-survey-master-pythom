from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import (
    LoginView as BaseLoginView,
    LogoutView as BaseLogoutView
)
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect

class CustomLoginView(BaseLoginView):
    template_name = 'auth/login.html'

class CustomLogoutView(BaseLogoutView):
    next_page = reverse_lazy('home')

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "auth/signup.html", {"form": form})

def custom_logout(request):
    logout(request)
    return redirect('home')

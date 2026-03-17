from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView as BaseLoginView, LogoutView as BaseLogoutView  # Add LogoutView import
from django.http.response import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse_lazy  # Import reverse_lazy for logout redirection


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "auth/signup.html", {"form": form})


class LoginView(BaseLoginView):
    template_name = "auth/login.html"
    redirect_authenticated_user = True


login = LoginView.as_view()


class LogoutView(BaseLogoutView):
    next_page = reverse_lazy("login")


logout = LogoutView.as_view()

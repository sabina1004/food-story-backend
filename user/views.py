
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .forms import LoginForm, RegisterationForm
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView
from django.urls import reverse_lazy

# def login_view(request):
#     form = LoginForm(request.POST or None)

#     if request.method == "POST" and form.is_valid():
#         username = form.cleaned_data["username"]
#         password = form.cleaned_data["password"]

#         user = authenticate(
#             request,
#             username=username,
#             password=password,
#         )

#         if user is not None:
#             login(request, user)
#             messages.success(request, 'Succussfully logged in!')
#             return redirect("user:login")
#         else:
#             messages.error(request, "Username or password is incorrect.")


#     return render(
#         request,
#         "login.html",
#         {"form": form},
#     )

class LoginPageView(LoginView):
    form_class = LoginForm
    template_name = "login.html"

class RegisterView(CreateView):
    template_name='register.html'
    form_class=RegisterationForm
    success_url= reverse_lazy('login')


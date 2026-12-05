from django.urls import path
from . import views
from .views import LoginPageView, RegisterView

app_name = "user"

urlpatterns = [
    #path("login/", views.login_view, name="login"),
    path("login/", LoginPageView.as_view(), name="login"),
    path("register/", RegisterView.as_view(), name="register")
]
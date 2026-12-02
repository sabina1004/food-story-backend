from django.urls import path
from .views import ContactCreateView
urlpatterns = [
    #path("", views.contact, name="contact"),
    path("", ContactCreateView.as_view(), name="contact"),
]

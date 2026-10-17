from django.urls import path
from .views import stories, story_detail

urlpatterns = [
    path('stories/', stories, name='stories'),
    path('stories/<int:pk>', story_detail, name='story_detail'),
]
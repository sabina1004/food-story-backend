from django.urls import path
from story.api.views import StoryAPIView, StoryReadUpdateDeleteView
urlpatterns = [
    path('stories/', StoryAPIView.as_view(), name='stories'),
    path('stories/<int:pk>', StoryReadUpdateDeleteView.as_view()),
    ]
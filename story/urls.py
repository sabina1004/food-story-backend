
from django.urls import path
from .views import (
    #stories,
    StoryListView,
    #story_detail,
    StoryDetailView,
    create_story,
    update_story,
    delete_story,
)


urlpatterns = [
    #path('stories/', stories, name='stories'),
    path('stories/', StoryListView.as_view(), name='stories'),
    #path('stories/<int:pk>/', story_detail, name='story_detail'),
    path('stories/<int:pk>/', StoryDetailView.as_view(), name='story_detail'),
    path('stories/create/', create_story, name='create_story'),
    path('stories/update/<int:pk>/', update_story, name='update_story'),
    path('stories/delete/<int:pk>/', delete_story, name='delete_story'),
]
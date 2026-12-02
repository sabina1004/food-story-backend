
from django.urls import path
from .views import (
    stories,
    story_detail,
    create_story,
    update_story,
    delete_story,
)

urlpatterns = [
    path('stories/', stories, name='stories'),

    path('stories/<int:pk>/', story_detail, name='story_detail'),

    path('stories/create/', create_story, name='create_story'),

    path('stories/update/<int:pk>/', update_story, name='update_story'),

    path('stories/delete/<int:pk>/', delete_story, name='delete_story'),
]
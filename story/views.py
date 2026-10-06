from django.shortcuts import render
from story.models import Story

def stories(request):
    stories = Story.objects.all()

    contex = {
        'stories': stories
    }
    return render(request, 'stories.html', contex)
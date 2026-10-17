from django.shortcuts import get_object_or_404, render
from .models import Story, Category
from django.db.models import Count

def stories(request):
    stories = Story.objects.all()

    contex = {
        'stories': stories
    }
    return render(request, 'stories.html', contex)

def story_detail(request, pk):
    story = get_object_or_404(Story, pk=pk)
    categories = Category.objects.annotate(
        story_count=Count('stories')
    )
    recent_stories = Story.objects.order_by('-publish_date')[:3]
    context = {
        'story': story,
        'categories': categories,
        'recent_stories': recent_stories,
    }
    return render(request, 'single.html', context)
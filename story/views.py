
from django.shortcuts import get_object_or_404, render, redirect
from django.db.models import Count
from django.contrib.auth.decorators import login_required

from .models import Story, Category
from .forms import CommentForm, StoryForm


def stories(request):
    all_stories = Story.objects.all().order_by('-publish_date')

    context = {
        'stories': all_stories,
    }

    return render(request, 'stories.html', context)


def story_detail(request, pk):
    story = get_object_or_404(Story, pk=pk)

    categories = Category.objects.annotate(
        story_count=Count('stories')
    )

    recent_stories = Story.objects.exclude(
        pk=story.pk
    ).order_by('-publish_date')[:3]

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)

        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.story = story
            comment.save()

            return redirect('story_detail', pk=story.pk)
    else:
        comment_form = CommentForm()

    context = {
        'story': story,
        'categories': categories,
        'recent_stories': recent_stories,
        'tags': story.tags.all(),
        'comment_form': comment_form,
    }

    return render(request, 'single.html', context)


@login_required
def create_story(request):
    if request.method == 'POST':
        form = StoryForm(request.POST, request.FILES)

        if form.is_valid():
            story = form.save(commit=False)
            story.author = request.user
            story.save()
            form.save_m2m()

            return redirect('story_detail', pk=story.pk)

    else:
        form = StoryForm()

    context = {
        'form': form,
    }

    return render(request, 'create_story.html', context)


@login_required
def update_story(request, pk):
    story = get_object_or_404(
        Story,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':
        form = StoryForm(
            request.POST,
            request.FILES,
            instance=story
        )

        if form.is_valid():
            form.save()
            return redirect('story_detail', pk=story.pk)

    else:
        form = StoryForm(instance=story)

    context = {
        'form': form,
        'story': story,
    }

    return render(request, 'update_story.html', context)


@login_required
def delete_story(request, pk):
    story = get_object_or_404(
        Story,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':
        story.delete()
        return redirect('stories')

    context = {
        'story': story,
    }

    return render(request, 'delete_story.html', context)


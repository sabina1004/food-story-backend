
from django.shortcuts import get_object_or_404, render, redirect
from django.db.models import Count
from django.contrib.auth.decorators import login_required

from .models import Story, Category
from .forms import CommentForm, StoryForm

from django.views.generic import ListView, DetailView

# def stories(request):
#     all_stories = Story.objects.all().order_by('-publish_date')

#     context = {
#         'stories': all_stories,
#     }

#     return render(request, 'stories.html', context)
class StoryListView(ListView):
    model = Story
    template_name = "stories.html"
    context_object_name = 'stories'
    ordering = ['-publish_date']

# def story_detail(request, pk):
#     story = get_object_or_404(Story, pk=pk)

#     categories = Category.objects.annotate(
#         story_count=Count('stories')
#     )

#     if request.method == 'POST':
#         comment_form = CommentForm(request.POST)

#         if comment_form.is_valid():
#             comment = comment_form.save(commit=False)
#             comment.story = story
#             comment.save()

#             return redirect('story_detail', pk=story.pk)
#     else:
#         comment_form = CommentForm()

#     context = {
#         'story': story,
#         'categories': categories,
#         'tags': story.tags.all(),
#         'comment_form': comment_form,
#     }

#     return render(request, 'single.html', context)
class StoryDetailView(DetailView):
    model = Story
    template_name = 'single.html'
    context_object_name = 'story'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.annotate(story_count = Count('stories'))
        context['tags'] = self.object.tags.all()
        context['comment_form'] = CommentForm()
        return context
    def post(self, request, *args, **kwargs):
        self.object = self.get.object()
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.story = self.object
            comment.save()
            return redirect('story_detail', pk=object.pk)
        context = self.get_context_data()
        context['comment_form'] = comment_form
        return self.render_to_response(context)

    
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


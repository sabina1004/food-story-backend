from django.contrib import admin
from .models import Story, Category, Tag, Comment

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'image', 'title', 'publish_date')
    list_display_links = ('id', 'title')
    search_fields = ('title', 'description')
    list_filter = ('publish_date',)
    ordering = ('-publish_date',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name',)

@admin.register(Tag)
class TagADmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'story', 'created_at')
    search_fields = ('name', 'text')
    list_filter = ('created_at',)
    



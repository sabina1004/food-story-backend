from rest_framework import serializers
from story.models import Story, Category, Tag

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields= ['id', 'name', 'slug']

class TagSerializers(serializers.ModelSerializer):
    class Meta:
        model=Tag
        fields = ['id', 'name', 'slug']

class StorySerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    tags= TagSerializers(many=True)
    class Meta:
        model=Story
        fields = ['id', 'title', 'description', 'image', 'category', 'tags', 'author', 'publish_date']

class StoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model=Story
        fields = ['id', 'title', 'description', 'image', 'category', 'tags', 'author', 'publish_date']

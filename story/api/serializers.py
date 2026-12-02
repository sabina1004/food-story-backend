from rest_framework import serializers
from story.models import Story
class StorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Story
        fields = '__all__'
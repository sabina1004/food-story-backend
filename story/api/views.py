from rest_framework.views import APIView
from story.models import Story
from django.http import JsonResponse
from story.api.serializers import StorySerializers, StoryListSerializers
from rest_framework.response import Response

class StoryAPIView(APIView):
    def get(self, request, *arg, **kwargs):
        stories = Story.objects.all()
        serializers = StorySerializers(stories, context =  {"request" : request}, many=True)
        return Response(serializers.data)

    def post(self, request, *arg, **kwargs):
        serializers = StoryListSerializers(data=request.data, context = {"request" : request})
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=201)
        return Response(serializers.errors, status=400)
    

class StoryReadUpdateDeleteView(APIView):
    def get(self, request, *arg, **kwargs):
        id = kwargs['pk']
        story = Story.objects.get(id=id)
        serializers = StorySerializers(story)
        return Response(serializers.data, status=200)

    def put(self, request, *arg, **kwargs):
        id = kwargs['pk']
        story = Story.objects.get(id=id)
        story.data = request.data
        serializer = StoryListSerializers(data=story.data, instance=story)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=200)

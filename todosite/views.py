from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.generics import GenericAPIView, mixins
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Todo
from .serializers import TodoSerializers


def todo_list(request):
    todos = Todo.objects.all().values()
    return JsonResponse(list(todos), safe=False)


class TodoView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.UpdateModelMixin,
    GenericAPIView,
):
    serializer_class = TodoSerializers
    queryset = Todo.objects.all().order_by('-created_date')
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

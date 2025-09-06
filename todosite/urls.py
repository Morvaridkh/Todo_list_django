from django.urls import path
from .views import todo_list, TodoView
urlpatterns = [
    path('todos/', todo_list),
    path('todos_api/', TodoView.as_view())
]
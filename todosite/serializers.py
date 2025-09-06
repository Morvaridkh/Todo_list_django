from rest_framework import serializers 
from .models import Todo

class TodoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Todo
        #fields = ['id', 'title', 'body', 'is_done', 'created_date', 'deadline_date']
        fields = '__all__'
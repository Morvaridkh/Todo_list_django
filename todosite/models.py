from django.db import models

class Todo(models.Model):

    title = models.CharField(max_length=100)
    body = models.TextField(verbose_name="body")
    is_done = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    deadline_date = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = ("Todos")
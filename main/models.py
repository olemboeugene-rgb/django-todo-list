from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Task(models.Model):
    body = models.CharField(max_length=255)
    created = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ('-created',)

    def __str__(self):
        return f'Task: {self.body} created on {self.created}'
    
from django import forms
from django.urls import path

class TaskForm(forms.Form):
    body = forms.CharField(max_length=255, label=False, widget=forms.TextInput(
        attrs={"placeholder": "Enter a task...",
               "class": "task-input"}
    ))

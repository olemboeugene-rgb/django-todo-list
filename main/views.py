from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Task
from .forms import TaskForm

def add_task(request):
    tasks = Task.objects.all()
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            Task.objects.create(body=cd['body'])
    else:
        form = TaskForm()
    return render(request, 'main/add_task.html', {'form':form, 'tasks':tasks})

@require_POST
def delete_todo(request, id):
    todo = get_object_or_404(Task, id=id)

    if request.method == "POST":
        todo.delete()
        return redirect('add_task')
    return redirect('add_task')

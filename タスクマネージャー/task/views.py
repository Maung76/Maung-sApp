from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def task_list(request):
    task= Task.objects.filter(completed=False, trashed=False) 
    form = TaskForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('task_list')

    return render(request, 'task/task_list.html', {'task': task, 'form': form})

def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = True 
    task.save()
    return redirect('task_list')

def completed_task(request):
    task = Task.objects.filter(completed=True, trashed=False)
    return render(request, 'task/completed.html', {'task': task})

def undo_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = False 
    task.save()
    return redirect('completed_task')

def move_to_trash(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.trashed = True
    task.save()
    return redirect('completed_task')

def trash_bin(request):
    task = Task.objects.filter(trashed=True)
    return render(request, 'task/trash.html', {'task': task})

def restore_from_trash(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.trashed = False
    task.completed = False
    task.save()
    return redirect('trash_bin')

def delete_forever(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('trash_bin')


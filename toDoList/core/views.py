from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def index(request):
    context = {'tasks':Task.objects.all()}

    if request.method == 'POST':
        if 'addTask' in request.POST:
            task = request.POST.get('task')
            # Check if it is not empty
            if task not in ["", " ", "  "]:
                new_task = Task(task=task)
                new_task.save()
                return redirect('index')
            return redirect('index')
        
        elif 'updateTask' in request.POST:
            task_id = request.POST.get('task_id')
            task_after_updating = request.POST.get('updatedTask')
            updatedTask = get_object_or_404(Task, id=task_id)
            updatedTask.task = task_after_updating
            updatedTask.save()
            return redirect('index')
        
        elif 'cancelUpdating' in request.POST:
            return redirect('index')

    # Show Task to update
    elif 'showTask' in request.GET:
        task_id = request.GET.get('task_id')
        updatedTask = get_object_or_404(Task, id=task_id)
        return render(request, 'index.html', {'updatedTask':updatedTask, 'tasks':Task.objects.all()})

    else:
        return render(request, 'index.html', context)


def delete_task(request, id):
    deleted_task = Task.objects.get(id=id)
    deleted_task.delete()
    return redirect('index')


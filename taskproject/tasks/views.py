from django.shortcuts import render , redirect
from django.shortcuts import get_object_or_404

from .models import Task

def home(request):
    tasks = Task.objects.all()
    return render(request, 'home.html', {'tasks': tasks})

def add_task(request):
    if request.method == "POST":
        title = request.POST.get('title')
        subject = request.POST.get('subject')
        due_date = request.POST.get('due_date')
        priority = request.POST.get('priority')

        Task.objects.create(
            title=title,
            subject=subject,
            due_date=due_date,
            priority=priority
        )
        return redirect('home')

    return render(request, 'add_task.html')


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('home')

def complete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = True
    task.save()
    return redirect('home')

def home(request):
    tasks = Task.objects.all()
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    pending_tasks = tasks.filter(completed=False).count()

    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks
    }

    return render(request, 'home.html', context)

def edit_task(request, task_id):
    task = Task.objects.get(id=task_id)

    if request.method == "POST":
        task.title = request.POST.get('title')
        task.subject = request.POST.get('subject')
        task.due_date = request.POST.get('due_date')
        task.priority = request.POST.get('priority')
        task.save()
        return redirect('home')

    return render(request, 'edit_task.html', {'task': task})
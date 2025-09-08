from django.shortcuts import render, redirect
from .models import Task
from django.utils import timezone
from datetime import datetime


def task_list(request):
    if request.method == "POST":
        delete_id = request.POST.get('delete')
        if delete_id:
            Task.objects.filter(id=delete_id).delete()
        return redirect('task_list')

    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def add_task(request):
    if request.method == "POST":
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        deadline_str = request.POST.get('deadline', '')
        deadline = timezone.make_aware(datetime.strptime(deadline_str, '%Y-%m-%dT%H:%M')) if deadline_str else None

        if title:
            Task.objects.create(title=title, description=description, deadline=deadline)
        return redirect('task_list')

    return render(request, 'tasks/add_task.html')
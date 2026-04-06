
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Task
from .forms import TaskForm


# Create your views here.
def index(request):
    all_tasks = Task.objects.all()
    return render(request, 'main/all_tasks.html', {'all_tasks': all_tasks})


def about(request):
    return HttpResponse('About page')


def contact(request):
    return HttpResponse('Contact page')


def unsolved_tasks(request):
    unsolved_tasks = Task.objects.filter(completed=False)
    return render(request, 'main/unsolved_tasks.html', {'unsolved_tasks': unsolved_tasks})


def solved_tasks(request):
    solved_tasks = Task.objects.filter(completed=True)
    return render(request, 'main/solved_tasks.html', {'solved_tasks': solved_tasks})


def task_detail(request, slug):
    task = get_object_or_404(Task, slug=slug)
    return render(request, 'main/task_detail.html', {'task': task})


def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            return redirect('main:task_detail', slug=task.slug)
    else:
        form = TaskForm()
    return render(request, 'main/create_task.html', {'form': form})


@require_POST
def delete_task(request, slug):
    task = get_object_or_404(Task, slug=slug)
    task.delete()
    return redirect('main:index')


def edit_task(request, slug):
    task = get_object_or_404(Task, slug=slug)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save()
            return redirect('main:task_detail', slug=task.slug)
    else:
        form = TaskForm(instance=task)
    return render(request, 'main/create_task.html', {'form': form})

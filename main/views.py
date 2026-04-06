
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from .models import Task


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


from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

from .models import Task
from .forms import TaskForm


# Create your views here.
@login_required
def index(request):
    today = timezone.now().date()
    week_later = today + timezone.timedelta(days=7)

    today_tasks = Task.objects.filter(
        author=request.user,
        deadline=today
    )

    week_tasks = Task.objects.filter(
        author=request.user,
        deadline__gt=today,
        deadline__lte=week_later
    )

    return render(request, 'main/index.html', {'today_tasks': today_tasks, 'week_tasks': week_tasks})


@login_required
@require_POST
def toggle_task(request, slug):
    task = get_object_or_404(Task, slug=slug, author=request.user)
    task.completed = not task.completed
    task.save()
    return redirect(request.META.get('HTTP_REFERER', 'main:index'))


@login_required
def all_tasks(request):
    all_tasks = Task.objects.filter(author=request.user)
    return render(request, 'main/all_tasks.html', {'all_tasks': all_tasks})


def about(request):
    return render(request, 'main/about.html')


def contact(request):
    return render(request, 'main/contact.html')


@login_required
def unsolved_tasks(request):
    unsolved_tasks = Task.objects.filter(author=request.user, completed=False)
    return render(request, 'main/unsolved_tasks.html', {'unsolved_tasks': unsolved_tasks})


@login_required
def solved_tasks(request):
    solved_tasks = Task.objects.filter(author=request.user, completed=True)
    return render(request, 'main/solved_tasks.html', {'solved_tasks': solved_tasks})


@login_required
def task_detail(request, slug):
    task = get_object_or_404(Task, slug=slug, author=request.user)
    return render(request, 'main/task_detail.html', {'task': task})


@login_required
def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.author = request.user
            task.save()
            return redirect('main:task_detail', slug=task.slug)
    else:
        form = TaskForm()
    return render(request, 'main/create_task.html', {'form': form})


@login_required
@require_POST
def delete_task(request, slug):
    task = get_object_or_404(Task, slug=slug, author=request.user)
    task.delete()
    return redirect('main:index')


@login_required
def edit_task(request, slug):
    task = get_object_or_404(Task, slug=slug, author=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save()
            return redirect('main:task_detail', slug=task.slug)
    else:
        form = TaskForm(instance=task)
    return render(request, 'main/create_task.html', {'form': form})

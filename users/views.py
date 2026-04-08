from django.shortcuts import render, redirect
from .forms import RegisterUserForm
from django.contrib.auth import login


def register(request):
    if request.method == 'POST':
        form = RegisterUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('main:index')
    else:
        form = RegisterUserForm()
    return render(request, 'register.html', {'form': form})

from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('solved_tasks/', views.solved_tasks, name='solved_tasks'),
    path('unsolved_tasks/', views.unsolved_tasks, name='unsolved_tasks'),
    path('task/<slug:slug>/', views.task_detail, name='task_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]

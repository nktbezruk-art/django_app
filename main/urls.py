from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('all_tasks/', views.all_tasks, name='all_tasks'),
    path('solved_tasks/', views.solved_tasks, name='solved_tasks'),
    path('unsolved_tasks/', views.unsolved_tasks, name='unsolved_tasks'),
    path('create_task/', views.create_task, name='create_task'),
    path('task/<slug:slug>/', views.task_detail, name='task_detail'),
    path('task/<slug:slug>/delete/', views.delete_task, name='delete_task'),
    path('task/<slug:slug>/edit/', views.edit_task, name='edit_task'),
    path('task/<slug:slug>/toggle/', views.toggle_task, name='toggle_task'),
]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('create/', views.create_task, name='create_task'),

    path('tasks/', views.task_list, name='task_list'),

    path(
        'complete/<int:task_index>/',
        views.complete_task,
        name='complete_task'
    ),

    path(
        'edit/<int:task_index>/',
        views.edit_task,
        name='edit_task'
    ),

    path(
        'delete/<int:task_index>/',
        views.delete_task,
        name='delete_task'
    ),
]

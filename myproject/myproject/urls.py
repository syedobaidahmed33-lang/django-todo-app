"""
App-level URL configuration for the tasks app.
The app_name allows us to use namespace like {% url 'tasks:index' %} in templates.
"""

from django.urls import path
from . import views

# Namespace for this app — used in templates as {% url 'tasks:viewname' %}
app_name = 'tasks'

urlpatterns = [
    # Home page — shows the task list
    path('', views.index, name='index'),

    # Add a new task
    path('add/', views.add, name='add'),

    # Delete a task by its index in the session list
    path('delete/<int:task_index>/', views.delete, name='delete'),
]

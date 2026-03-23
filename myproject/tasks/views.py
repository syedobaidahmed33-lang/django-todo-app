"""
Views for the tasks app.
Each view function receives a request and returns a response.
"""

from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse

from .forms import NewTaskForm


def index(request):
    """
    Home page view — displays the current user's task list.
    Tasks are stored in request.session, so each user sees only their own tasks.
    """
    # Retrieve the task list from the session; default to empty list if none exists
    tasks = request.session.get('tasks', [])

    return render(request, 'tasks/index.html', {
        'tasks': tasks,
    })


# This view handles both showing the form (GET) and processing it (POST)
def add(request):
    """
    Add task view — shows the form on GET, processes it on POST.
    """
    if request.method == 'POST':
        # Bind the submitted data to the form
        form = NewTaskForm(request.POST)

        if form.is_valid():
            # Extract validated fields from form.cleaned_data
            title = form.cleaned_data['title']
            priority = form.cleaned_data['priority']

            # Build a task dict and append it to the session list
            # We use list() to create a copy — Django only saves sessions when
            # the session object itself is reassigned, not mutated in place
            current_tasks = list(request.session.get('tasks', []))
            current_tasks.append({'title': title, 'priority': priority, 'done': False})
            request.session['tasks'] = current_tasks

            # Redirect to the index page after a successful form submission
            return HttpResponseRedirect(reverse('tasks:index'))
    else:
        # GET request — show an empty form
        form = NewTaskForm()

    return render(request, 'tasks/add.html', {'form': form})


def delete(request, task_index):
    """
    Delete view — removes a task by its index from the session list.
    Only processes POST requests (the delete button is inside a form).
    """
    if request.method == 'POST':
        tasks = list(request.session.get('tasks', []))

        # Only delete if the index is valid
        if 0 <= task_index < len(tasks):
            tasks.pop(task_index)
            request.session['tasks'] = tasks

    # Always redirect back to the index after deletion
    return HttpResponseRedirect(reverse('tasks:index'))

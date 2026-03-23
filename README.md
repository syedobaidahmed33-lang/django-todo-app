# django-todo-app
# My Task List — Django Web App

A simple personal to-do list built with Django. Each visitor gets their own private task list stored in their browser session — no login required. You can add tasks with a title and priority level (Low, Medium, High), view them colour-coded on the home page, and delete them one by one.

## How to Run Locally

```bash
# 1. Install Django
pip install django

# 2. Navigate into the project folder
cd myproject

# 3. Create the session database table
python manage.py migrate

# 4. Start the development server
python manage.py runserver
```

Then open **http://127.0.0.1:8000/** in your browser.

## Project Structure

```
myproject/
├── myproject/          # Project config (settings, root urls)
│   ├── settings.py
│   └── urls.py
├── tasks/              # The to-do list app
│   ├── static/tasks/styles.css
│   ├── templates/tasks/
│   │   ├── layout.html   # Base template
│   │   ├── index.html    # Task list page
│   │   └── add.html      # Add task page
│   ├── forms.py
│   ├── urls.py
│   └── views.py
└── manage.py
```

## Features Demonstrated

- Django project with a registered app (`tasks`) in `INSTALLED_APPS`
- Project-level `urls.py` using `include()` to delegate to the app
- App-level `urls.py` with `app_name = 'tasks'` for URL namespacing
- Two view functions: `index` (list) and `add` (GET + POST form handling)
- `HttpResponseRedirect` + `reverse()` after form submission (Post/Redirect/Get pattern)
- Base template (`layout.html`) with `{% block %}` inherited by all pages
- `{% for %}` / `{% empty %}` to render the task list or an empty-state message
- `{% if %}` for field-level form error display
- `{% url 'tasks:viewname' %}` — no hardcoded URLs anywhere
- `NewTaskForm` inheriting from `forms.Form` with `CharField` and `ChoiceField`
- `form.is_valid()` and `form.cleaned_data` for safe form processing
- `{% csrf_token %}` in every POST form
- `request.session` to store each user's tasks independently
- CSS in `tasks/static/tasks/styles.css`, loaded with `{% load static %}`

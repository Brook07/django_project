q

# Task Manager

A simple Django task manager built step by step. The project currently supports:

- A Bootstrap welcome page
- Creating tasks
- Viewing all saved tasks
- Editing existing tasks
- Managing tasks through Django admin
- SQLite database storage

## 1. Project Structure

```text
task_manager/
├── manage.py                 # Django command-line entry point
├── db.sqlite3                # Local SQLite database
├── home/                     # Main application
│   ├── admin.py              # Admin registration
│   ├── forms.py              # TaskForm
│   ├── models.py             # Task database model
│   ├── urls.py               # App URL patterns
│   ├── views.py              # Function-based views
│   ├── migrations/           # Database migration files
│   └── templates/home/       # HTML templates
└── task_manager/             # Project configuration
    ├── settings.py
    ├── urls.py
    ├── asgi.py
    └── wsgi.py
```

## 2. Run the Project

Open a terminal in the folder containing `manage.py`:

```bash
cd /home/utsav/Documents/django_project/task_manager
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

If the virtual environment does not exist, create it and install Django:

```bash
python -m venv venv
source venv/bin/activate
python -m pip install django
```

Apply database migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open this address in a browser:

```text
http://127.0.0.1:8000/
```

## 3. Database Model

The database blueprint is defined in `home/models.py`.

```python
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    priority = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```

### What each field does

| Field           | Purpose                                           |
| --------------- | ------------------------------------------------- |
| `title`       | Short name of the task                            |
| `description` | More information about the task                   |
| `due_date`    | Date by which the task should be finished         |
| `priority`    | Priority label such as Low, Medium, or High       |
| `status`      | Progress label such as Todo, In Progress, or Done |
| `created_at`  | Automatically records when the task was created   |

After changing a model, create and apply a migration:

```bash
python manage.py makemigrations home
python manage.py migrate
```

## 4. ModelForm

`home/forms.py` contains `TaskForm`. A ModelForm creates an HTML form from the model and validates submitted data.

```python
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            'title',
            'description',
            'due_date',
            'priority',
            'status',
        ]
```

`created_at` is not included because it is generated automatically by Django. The form also adds Bootstrap's `form-control` class and gives `due_date` a browser date picker.

## 5. Function-Based Views

The views are in `home/views.py`.

### List tasks

```python
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'home/task_list.html', {'tasks': tasks})
```

This gets all database records and sends them to the list template.

### Create a task

```python
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task created successfully.')
            return redirect('task_list')
    else:
        form = TaskForm()

    return render(request, 'home/task_form.html', {'form': form})
```

The same view has two jobs:

1. On `GET`, it displays an empty form.
2. On `POST`, it validates and saves the submitted form.

### Edit a task

```python
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully.')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'home/task_form.html', {'form': form})
```

Passing `instance=task` tells Django to update the existing row instead of creating a new row.

## 6. URL Routing

The project URL file includes the `home` app:

```python
path('', include('home.urls')),
```

The app routes are in `home/urls.py`:

```python
urlpatterns = [
    path('', views.show_home, name='show_home'),
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/edit/', views.task_update, name='task_update'),
]
```

### Available pages

| URL                   | Purpose            |
| --------------------- | ------------------ |
| `/`                 | Welcome page       |
| `/tasks/`           | View saved tasks   |
| `/tasks/create/`    | Create a task      |
| `/tasks/<id>/edit/` | Edit one task      |
| `/admin/`           | Django admin panel |

## 7. Templates and Design Process

Templates are stored in `home/templates/home/`.

### Home page

The home page uses:

- Bootstrap 5 from a CDN
- A light blue-gray background
- A centered white welcome panel
- A primary button for viewing tasks
- An outlined button for creating a task

Example Bootstrap button:

```html
<a class="btn btn-primary btn-lg" href="{% url 'task_list' %}">
  View tasks
</a>
```

### Task list page

The list page uses a responsive Bootstrap table. Each task displays its title, description, due date, priority, status, and an Edit button.

The `{% empty %}` block gives the user a helpful message when the database has no tasks:

```django
{% for task in tasks %}
  <tr>
    <td>{{ task.title }}</td>
  </tr>
{% empty %}
  <p>No tasks yet. Create your first task to get started.</p>
{% endfor %}
```

### Create and edit form

The same `task_form.html` template is shared by create and edit. The template checks whether the form has an existing primary key:

```django
{% if form.instance.pk %}
  Edit task
{% else %}
  Create a task
{% endif %}
```

Every POST form includes CSRF protection:

```django
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button class="btn btn-primary" type="submit">Save task</button>
</form>
```

The CSRF token protects forms from unwanted requests from other websites.

## 8. Django Admin

`home/admin.py` registers the model and improves the admin table:

```python
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'due_date', 'priority', 'status', 'created_at')
    list_filter = ('priority', 'status', 'due_date')
    search_fields = ('title', 'description')
```

Create an admin user:

```bash
python manage.py createsuperuser
```

Then visit:

```text
http://127.0.0.1:8000/admin/
```

## 9. Useful Development Commands

Check the project for configuration problems:

```bash
python manage.py check
```

Run tests:

```bash
python manage.py test
```

Open the Django shell:

```bash
python manage.py shell
```

Example shell query:

```python
from home.models import Task
Task.objects.all()
```

## 10. How a New Task Moves Through the Application

```text
User opens /tasks/create/
        |
        v
task_create view displays TaskForm
        |
        v
User submits the form with POST
        |
        v
TaskForm validates the data
        |
        v
form.save() writes a row to SQLite
        |
        v
User is redirected to /tasks/
        |
        v
task_list reads the row and displays it
```

## 11. Current Next Steps

The project has a `task_confirm_delete.html` template prepared, but delete behavior is not currently connected to a view or URL. A natural next feature is:

1. Add a `task_delete` view.
2. Add a delete URL using the task primary key.
3. Add a Delete button to the task list.
4. Show the confirmation template before deletion.

Other useful improvements would be adding choices for priority and status, user accounts, pagination, and automated tests for creating and editing tasks.

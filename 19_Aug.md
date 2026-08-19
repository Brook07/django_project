# Django Class Summary - 19 Aug

Today we learned how Django models connect with the database and how those records can be managed from the Django admin dashboard.

## 1. Created a Model

We wrote a `Student` model inside `home/models.py`.

```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    city = models.CharField(max_length=100, default='')
```

This model tells Django that every student record should have a name, age, email, and city.

## 2. Made and Applied Migrations

After creating the model, we ran:

```powershell
python manage.py makemigrations
python manage.py migrate
```

`makemigrations` created the migration file:

```text
home/migrations/0001_initial.py
```

This file stores the instructions for creating the `Student` table.

`migrate` applied those instructions to the database:

```text
db.sqlite3
```

So the `Student` model became a real table in the database.

## 3. Created a Superuser

We used:

```powershell
python manage.py createsuperuser
```

This created an admin account for logging into:

```text
http://127.0.0.1:8000/admin/
```

The admin page is Django's built-in dashboard for managing database data.

## 4. Registered the Model in Admin

We registered the `Student` model inside `home/admin.py`.

```python
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age')
    search_fields = ('name', 'email')
    list_filter = ('city',)
```

This made the `Student` model visible and manageable from the admin dashboard.

## 5. Customized the Admin Dashboard

We used these admin options:

| Option | Use |
| --- | --- |
| `list_display` | Shows selected fields in the admin list page |
| `search_fields` | Adds a search box for selected fields |
| `list_filter` | Adds filters on the right side of the admin page |

Because of this, the admin dashboard became easier to use. We could see student data clearly, search by name or email, and filter students by city.

## Final Flow

```text
models.py -> makemigrations -> 0001_initial.py -> migrate -> db.sqlite3 -> admin.py -> admin dashboard
```

In short, we created a `Student` database table using Django models, applied migrations, created an admin user, registered the model in admin, and customized how student data appears in the web dashboard.

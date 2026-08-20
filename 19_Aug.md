# Django Migration Commands

## Commands

```powershell
python manage.py makemigrations
python manage.py migrate
```

## What does `python manage.py makemigrations` do?

This command checks the changes made inside Django model files, such as:

```text
home/models.py
products/models.py
accounts/models.py
```

If Django finds a new model, changed field, deleted field, or updated table structure, it creates a migration file.

Example:

```text
home/migrations/0001_initial.py
```

This migration file does not directly change the database. It only stores instructions for what database changes are needed.

Example changes:

- Create a new table
- Add a new column
- Remove a column
- Change a field type
- Add default values

## What does `python manage.py migrate` do?

This command applies the migration files to the actual database.

In this project, the database file is:

```text
db.sqlite3
```

So after running `migrate`, Django updates `db.sqlite3` according to the migration files.

For example, if `makemigrations` created a migration for a new model, then `migrate` creates the real database table for that model.

## Simple Difference

| Command | Work |
| --- | --- |
| `python manage.py makemigrations` | Creates migration files from model changes |
| `python manage.py migrate` | Applies those migration files to the database |

## Why are these commands useful?

These commands keep Django models and the database connected.

In Django, we usually create database tables by writing Python classes inside `models.py`. But the database does not automatically change just because we edited `models.py`.

That is why we use migrations.

## Normal Workflow

Whenever you change `models.py`, run:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Then Django updates the database based on your model changes.

## Example

If you create this model:

```python
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
```

Then run:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Django will create a table in the database for storing contact form data.

## Short Explanation

`makemigrations` prepares the database changes.

`migrate` applies those changes to the database.






#-------------------------------------------------

python manage.py createsuperuser

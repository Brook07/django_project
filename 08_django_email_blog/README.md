# Django Email Blog

This project implements the email and blog examples from the supplied PDF:

- `Blog` model with title, content, author, and creation timestamp
- Django admin registration
- `pre_save` and `post_save` signals
- HTML email at `/send-email/`
- Bulk HTML email at `/bulk-email/`

The console email backend is enabled for local development, so messages are
printed in the terminal instead of sent to real addresses.

## Run

```bash
cd django_email_blog
source .venv/bin/activate
python manage.py migrate
python manage.py runserver
```

## Test

```bash
python manage.py test
```
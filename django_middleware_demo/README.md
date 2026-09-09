# Django Middleware Demo

This project is a small, runnable implementation of the supplied Django Middleware
guide. It is intentionally separate from the other projects in this repository.

## What middleware is

Middleware is a chain of callables that Django runs around the view. It can inspect
or change the request before the view runs and inspect or change the response after
the view returns.

```text
Request -> Middleware A -> Middleware B -> View
Response <- Middleware A <- Middleware B <- View
```

This is sometimes called the onion model: the first middleware entered is the last
one exited.

## How `get_response` works

`get_response` is the next callable in the chain. Calling it passes control inward:

```python
def middleware(request):
    # Before the view or next middleware
    response = get_response(request)
    # After the view or next middleware
    return response
```

The final callable eventually invokes the URL-matched view. Middleware should always
return an `HttpResponse`-like object unless it deliberately short-circuits with its
own response.

## Function-based middleware

`request_logger` in `demo/middleware.py` is a middleware factory. Its outer function
runs when Django builds the middleware chain, normally once per process. The nested
function runs for every request. This example measures request time and adds an
`X-Request-Time-ms` response header.

## Class-based middleware

`OnionMiddleware` uses the same protocol in class form:

- `__init__(get_response)` stores the next callable and runs during setup.
- `__call__(request)` runs for every request.
- Code before `self.get_response(request)` runs on the way in.
- Code after it runs on the way out.

## Special hooks

The project also demonstrates Django's optional hooks:

| Hook | When it runs | This project |
| --- | --- | --- |
| `process_view()` | Just before the selected view | Logs the view name; returning `None` continues normally |
| `process_exception()` | When a view raises an exception | Returns a controlled HTTP 500 response |
| `process_template_response()` | When a view returns `TemplateResponse` | Changes `display_name` before rendering |

`process_view()` can return an `HttpResponse` to skip the view entirely. The demo
returns `None`, so the view runs. In production, exception middleware should avoid
showing raw exception text to users; this example logs the exception type and returns
a generic message instead.

## `TemplateResponse` versus `render`

`render()` produces a response whose HTML is rendered inside the view. A
`TemplateResponse` keeps the template and context separate until later in Django's
response handling. That gives `process_template_response()` a chance to change the
context first.

The `/user/` view supplies `Original value from the view`, while
`TemplateContextMiddleware` changes it to `Value changed by middleware` before the
template is rendered.

## Project layout

```text
django_middleware_demo/
|-- manage.py
|-- requirements.txt
|-- README.md
|-- config/
|   |-- settings.py       # Middleware is registered here
|   `-- urls.py           # Demo URLs
`-- demo/
    |-- middleware.py     # All custom middleware examples
    |-- views.py
    |-- tests.py
    `-- templates/demo/user_info.html
```

## Run the project

From this directory:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

Then visit:

- `http://127.0.0.1:8000/` to see the normal view and response header.
- `http://127.0.0.1:8000/error/` to see `process_exception()` handle an error.
- `http://127.0.0.1:8000/user/` to see `process_template_response()` change context.

The terminal shows initialization once and the before/after order for each request.

## Verify the implementation

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py test
```

The tests confirm normal request flow, controlled exception handling, and delayed
template context modification.
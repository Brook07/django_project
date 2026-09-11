a

# Django Middleware Demo

This project is a small, runnable Django application that demonstrates how
middleware wraps a request, a view, and the response returned to the browser. It
is intentionally separate from the other projects in this repository.

The home page presents the request pipeline visually, while the other two routes
demonstrate template-response and exception middleware hooks.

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

## Middleware included in this demo

The custom middleware is registered in `config/settings.py` in this order:

1. `request_logger` (function-based middleware)
2. `OnionMiddleware` (class-based middleware)
3. `ProcessViewMiddleware`
4. `ExceptionMiddleware`
5. `TemplateContextMiddleware`

The standard Django middleware remains before these custom entries. Middleware
order matters because each layer enters in order and exits in reverse order.

### Function-based middleware

`request_logger` in `demo/middleware.py` is a middleware factory. Its outer function
runs when Django builds the middleware chain, normally once per process. The nested
function runs for every request. This example measures request time and adds an
`X-Request-Time-ms` response header. It also creates a unique `X-Request-ID`,
stores it on the request for views and logging, and returns it to the browser.
The matching `Server-Timing` header lets browser developer tools display the
middleware duration as a performance metric.

### Class-based middleware

`OnionMiddleware` uses the same protocol in class form:

- `__init__(get_response)` stores the next callable and runs during setup.
- `__call__(request)` runs for every request.
- Code before `self.get_response(request)` runs on the way in.
- Code after it runs on the way out.

## Special hooks

The project also demonstrates Django's optional hooks:

| Hook                            | When it runs                              | This project                                                            |
| ------------------------------- | ----------------------------------------- | ----------------------------------------------------------------------- |
| `process_view()`              | Just before the selected view             | Logs the view name and returns`None`, so the view continues normally. |
| `process_exception()`         | When a view raises an exception           | Returns a controlled HTTP 500 response.                                 |
| `process_template_response()` | When a view returns a`TemplateResponse` | Changes`display_name` before rendering.                               |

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
template is rendered. The home page also uses `TemplateResponse`, so the template
response hook participates in the normal request flow there.

## Demo routes

| URL         | Purpose                                                                           |
| ----------- | --------------------------------------------------------------------------------- |
| `/`       | Shows the request pipeline and the request ID.                                   |
| `/user/`  | Shows`process_template_response()` changing template context.                   |
| `/error/` | Raises a controlled`ValueError` so `process_exception()` can return HTTP 500. |
| `/admin/` | Django's standard admin route.                                                    |

To inspect the timing header from the command line:

```bash
curl -I http://127.0.0.1:8000/
```

The response includes `X-Request-ID`, `X-Request-Time-ms`, and `Server-Timing`.
The request ID is useful for matching a browser response to server-side logs.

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
    |-- middleware.py          # All custom middleware examples
    |-- views.py               # Three demo views
    |-- tests.py               # Middleware behavior tests
    `-- templates/demo/        # Home and TemplateResponse pages
```

## Run the project

From `django_middleware_demo/`:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

Then visit:

- `http://127.0.0.1:8000/` to see the request pipeline and response header.
- `http://127.0.0.1:8000/error/` to see `process_exception()` handle an error.
- `http://127.0.0.1:8000/user/` to see `process_template_response()` change context.

The terminal prints middleware initialization once, then logs the selected view and
the before/after order for each request. The development server uses Django's
default `DEBUG = True` setting; do not use these settings as-is in production.

## Verify the implementation

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py test
```

The tests confirm normal request flow, controlled exception handling, and delayed
template context modification.

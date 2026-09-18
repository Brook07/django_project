import time
from uuid import uuid4

from django.http import HttpResponse


def request_logger(get_response):
    """Function middleware: setup once, then run before and after each request."""
    print('request_logger initialized once')

    def middleware(request):
        request_id = uuid4().hex
        request.request_id = request_id
        started_at = time.perf_counter()
        response = get_response(request)
        duration_ms = (time.perf_counter() - started_at) * 1000
        response['X-Request-ID'] = request_id
        response['X-Request-Time-ms'] = f'{duration_ms:.2f}'
        response['Server-Timing'] = f'middleware;dur={duration_ms:.2f}'
        return response

    return middleware


class OnionMiddleware:
    """Class middleware that demonstrates the request/response onion order."""

    def __init__(self, get_response):
        self.get_response = get_response
        print('OnionMiddleware initialized once')

    def __call__(self, request):
        print(f'Before view: {request.path}')
        response = self.get_response(request)
        print(f'After view: {request.path}')
        return response


class ProcessViewMiddleware:
    """Runs immediately before the selected view and allows short-circuiting."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
        print(f'process_view: {view_func.__name__}')
        return None


class ExceptionMiddleware:
    """Converts an unhandled view exception into a controlled response."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        print(f'process_exception: {exception.__class__.__name__}')
        return HttpResponse(
            'The request could not be completed.',
            status=500,
        )


class TemplateContextMiddleware:
    """Changes context data while a TemplateResponse is still unrendered."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_template_response(self, request, response):
        response.context_data['display_name'] = 'Value changed by middleware'
        return response
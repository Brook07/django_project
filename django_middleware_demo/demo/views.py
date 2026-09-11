from django.http import HttpResponse
from django.template.response import TemplateResponse


def home(request):
	return TemplateResponse(
		request,
		'demo/home.html',
		{
			'http_method': request.method,
			'path': request.path,
			'request_id': request.request_id,
			'pipeline_steps': [
				('01', 'Request enters', 'Django receives the browser request.'),
				('02', 'Function middleware', 'request_logger starts the timer.'),
				('03', 'Onion middleware', 'The request moves inward before the view.'),
				('04', 'process_view()', 'The selected view is identified.'),
				('05', 'View executes', 'home() returns a TemplateResponse.'),
				('06', 'Response exits', 'The timer adds X-Request-Time-ms.'),
			],
			'hooks': [
				('process_view', 'Before the view', 'Logs the selected view and continues.'),
				('process_template_response', 'Before rendering', 'Can change template context.'),
				('process_exception', 'Only on errors', 'Converts a view exception into HTTP 500.'),
				('response timing', 'After the view', 'Adds the measured duration as a header.'),
			],
		}
	)


def error_demo(request):
	raise ValueError('This is a controlled demo exception.')


def user_info(request):
	return TemplateResponse(
		request,
		'demo/user_info.html',
		{
			'display_name': 'Original value from the view',
			'original_display_name': 'Value before middleware',
		},
	)

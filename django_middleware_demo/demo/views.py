from django.http import HttpResponse
from django.template.response import TemplateResponse


def home(request):
	return HttpResponse('Home view executed successfully.')


def error_demo(request):
	raise ValueError('This is a controlled demo exception.')


def user_info(request):
	return TemplateResponse(
		request,
		'demo/user_info.html',
		{'display_name': 'Original value from the view'},
	)

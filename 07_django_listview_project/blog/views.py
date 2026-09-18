from django.contrib.auth import get_user_model
from django.http import HttpResponse


def home(request):
	user_model = get_user_model()
	return HttpResponse(
		'<h1>Custom User and Signals Demo</h1>'
		f'<p>Active user model: {user_model._meta.label}</p>'
		'<p>Custom authentication and signal handlers are ready.</p>'
		'<p>Visit <a href="/admin/">/admin/</a> to manage users.</p>'
	)

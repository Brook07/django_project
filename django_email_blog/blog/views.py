from django.core.mail import EmailMessage, EmailMultiAlternatives
from django.http import HttpResponse
from django.template.loader import render_to_string


def send_test_email(request):
	subject = 'Welcome to My Blog'
	html_content = render_to_string(
		'email/welcome_email.html',
		{'username': 'Elina', 'course': 'Django Tutorial'},
	)
	email = EmailMessage(
		subject,
		html_content,
		'noreply@example.com',
		['subscriber@example.com'],
	)
	email.content_subtype = 'html'
	email.send()
	return HttpResponse('Test email sent successfully!')


def send_bulk_email(request):
	subject = 'Welcome to our Platform'
	from_email = 'noreply@example.com'
	recipient_list = ['user1@example.com', 'user2@example.com']
	html_content = render_to_string(
		'email/welcome_email.html',
		{'username': 'Mohit', 'course': 'Django Tutorial'},
	)
	email = EmailMultiAlternatives(
		subject,
		'Welcome to our platform.',
		from_email,
		recipient_list,
	)
	email.attach_alternative(html_content, 'text/html')
	email.send()
	return HttpResponse('Bulk emails sent successfully!')

from django.test import TestCase
from django.contrib.auth import get_user_model
from unittest.mock import patch

from .signals import notification


class CustomUserTests(TestCase):
	def test_user_manager_uses_email(self):
		user = get_user_model().objects.create_user(
			email='person@example.com',
			password='strong-password-123',
		)

		self.assertEqual(user.email, 'person@example.com')
		self.assertTrue(user.check_password('strong-password-123'))
		self.assertEqual(str(user), 'person@example.com')

	def test_superuser_defaults_are_set(self):
		user = get_user_model().objects.create_superuser(
			email='admin@example.com',
			password='strong-password-123',
		)

		self.assertTrue(user.is_staff)
		self.assertTrue(user.is_superuser)

	def test_custom_notification_signal(self):
		with patch('builtins.print') as mocked_print:
			notification.send(sender='test', request='request', user='user')

		mocked_print.assert_any_call('Notification')

	def test_home_page(self):
		response = self.client.get('/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'blog.CustomUser')

from django.test import TestCase

from .models import Blog


class BlogTests(TestCase):
	def test_blog_model_string(self):
		blog = Blog.objects.create(
			title='Django Signals',
			content='A post about signals.',
			author='Elina',
		)

		self.assertEqual(str(blog), 'Django Signals')

	def test_send_email_route(self):
		response = self.client.get('/send-email/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'Test email sent successfully!')

	def test_bulk_email_route(self):
		response = self.client.get('/bulk-email/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'Bulk emails sent successfully!')

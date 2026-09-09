from django.test import TestCase


class MiddlewareDemoTests(TestCase):
	def test_home_view_runs_through_middleware(self):
		response = self.client.get('/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'Home view executed successfully.')

	def test_exception_middleware_returns_friendly_response(self):
		response = self.client.get('/error/')

		self.assertEqual(response.status_code, 500)
		self.assertContains(
			response,
			'The request could not be completed.',
			status_code=500,
		)

	def test_template_response_context_can_be_changed(self):
		response = self.client.get('/user/')

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, 'Value changed by middleware')
		self.assertNotContains(response, 'Original value from the view')

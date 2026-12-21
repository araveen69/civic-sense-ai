import unittest

from app import app


class HowItWorksTests(unittest.TestCase):
    def test_page_is_linked_from_navigation_and_explains_reporting_flow(self):
        response = app.test_client().get('/how-it-works')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'How CivicSense works', response.data)
        self.assertIn(b'href="/how-it-works"', response.data)
        self.assertIn(b'Let AI Decide', response.data)
        self.assertIn(b'tracking ID', response.data)
        self.assertIn(b'What You Can Report', response.data)
        self.assertIn(b'Potholes &amp; Road Damage', response.data)
        self.assertIn(b'Pothole on Main St.', response.data)
        self.assertIn(b'Road Maintenance', response.data)
        self.assertIn(b'AI in Action', response.data)
        self.assertIn(b'Public Works Department', response.data)
        self.assertEqual(response.data.count(b'class="how-step-icon"'), 4)
        self.assertEqual(response.data.count(b'class="how-category-icon"'), 6)
        self.assertIn(b'Are my contact details visible on the Public Dashboard?', response.data)
        self.assertIn(b'Category and priority are automated estimates', response.data)


if __name__ == '__main__':
    unittest.main()

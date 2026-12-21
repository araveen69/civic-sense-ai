import unittest

from app import app


class AboutPageTests(unittest.TestCase):
    def test_about_page_and_navigation_order(self):
        response = app.test_client().get('/about')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'About - CivicSense AI', response.data)
        self.assertIn(b'<a class="nav-link active" href="/about">About</a>', response.data)

        nav = response.data.split(b'<ul class="navbar-nav ms-auto">', 1)[1]
        nav = nav.split(b'</ul>', 1)[0]
        labels = (b'Home', b'About', b'How it works', b'Report Issue',
                  b'Feedback', b'Public Dashboard', b'Admin')
        positions = [nav.index(b'>' + label + b'</a>') for label in labels]
        self.assertEqual(positions, sorted(positions))
        self.assertIn(b'OUR MISSION', response.data)
        self.assertIn(b'Turning everyday observations into faster civic action', response.data)
        self.assertIn(b'Why We Built CivicSense AI', response.data)
        self.assertIn(b'The Traditional Friction', response.data)
        self.assertIn(b'The CivicSense Approach', response.data)
        self.assertIn(b'What Makes CivicSense Different', response.data)
        self.assertEqual(response.data.count(b'class="about-pillar-card h-100"'), 4)
        self.assertIn(b'Responsible AI &amp; Privacy', response.data)
        self.assertIn(b'Share your feedback', response.data)
        self.assertIn(b'href="/feedback"', response.data)
        self.assertIn(b'Open CivicSense Assistant', response.data)


if __name__ == '__main__':
    unittest.main()

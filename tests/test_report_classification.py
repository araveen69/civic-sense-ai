import io
import unittest
from unittest.mock import patch

import app as app_module
from app import app
from models.ai_classifier import ClassifierUnavailableError
from models.db_models import Report


class ReportClassificationTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def _report_data(self, category):
        return {
            'name': 'Test Reporter',
            'email': 'reporter@example.com',
            'category': category,
            'image': (io.BytesIO(b'image'), 'issue.jpg'),
        }

    def test_manual_category_does_not_load_ai_model(self):
        with app.app_context(), \
                patch.object(app_module, 'save_uploaded_image',
                             return_value='uploads/test-image.jpg'), \
                patch.object(app_module.classifier, 'predict') as predict, \
                patch.object(app_module.classifier, 'analyze_severity',
                             return_value=30), \
                patch.object(app_module, 'check_duplicate', return_value=None), \
                patch.object(app_module, 'generate_tracking_id',
                             return_value='CIV-TEST'), \
                patch.object(app_module, 'notify_department'), \
                patch.object(app_module.db.session, 'add') as add, \
                patch.object(app_module.db.session, 'commit'):
            response = self.client.post(
                '/report',
                data=self._report_data('garbage'),
                content_type='multipart/form-data'
            )

        self.assertEqual(response.status_code, 302)
        predict.assert_not_called()
        report = next(
            call.args[0] for call in add.call_args_list
            if isinstance(call.args[0], Report)
        )
        self.assertEqual(report.category, 'garbage')
        self.assertEqual(report.ai_confidence, 0.0)

    def test_ai_model_unavailable_shows_error_instead_of_failing_request(self):
        with patch.object(app_module, 'save_uploaded_image',
                          return_value='uploads/test-image.jpg'), \
                patch.object(
                    app_module.classifier,
                    'predict',
                    side_effect=ClassifierUnavailableError('Model unavailable.')
                ), \
                patch.object(app_module.os, 'remove') as remove:
            response = self.client.post(
                '/report',
                data=self._report_data(''),
                content_type='multipart/form-data',
                follow_redirects=True
            )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Model unavailable.', response.data)
        remove.assert_called_once()


if __name__ == '__main__':
    unittest.main()

import os
import tempfile
import unittest
from types import SimpleNamespace

import torch
from PIL import Image

from models.ai_classifier import CATEGORY_PROMPTS, CivicAIClassifier


class FakeProcessor:
    def __init__(self):
        self.prompts = None

    def __call__(self, *, text, images, return_tensors, padding):
        self.prompts = text
        self.image = images
        return {}


class FakeModel:
    def __init__(self, logits):
        self.logits = logits

    def __call__(self, **inputs):
        return SimpleNamespace(
            logits_per_image=torch.tensor([self.logits], dtype=torch.float32)
        )


class AIClassifierTests(unittest.TestCase):
    def test_predict_uses_local_image_and_returns_best_category(self):
        logits = [0.0] * len(CATEGORY_PROMPTS)
        logits[list(CATEGORY_PROMPTS).index('garbage')] = 5.0
        classifier = CivicAIClassifier(model_name='test-model')
        classifier.processor = FakeProcessor()
        classifier.model = FakeModel(logits)
        classifier._torch = torch

        with tempfile.TemporaryDirectory() as temp_dir:
            image_path = os.path.join(temp_dir, 'issue.png')
            Image.new('RGB', (24, 24), color='white').save(image_path)

            category, confidence = classifier.predict(image_path)

        self.assertEqual(category, 'garbage')
        self.assertGreater(confidence, 90)
        self.assertEqual(classifier.processor.prompts, list(CATEGORY_PROMPTS.values()))
        self.assertEqual(classifier.processor.image.mode, 'RGB')


if __name__ == '__main__':
    unittest.main()

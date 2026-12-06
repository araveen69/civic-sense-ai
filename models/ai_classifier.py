"""
Local zero-shot image classification for Civic Sense reports.
"""

import os

import cv2
import numpy as np
from PIL import Image

CATEGORIES = [
    'pothole', 'garbage', 'streetlight', 'water_leakage',
    'graffiti', 'broken_sidewalk', 'illegal_dumping',
    'drainage', 'traffic_signal', 'other'
]

CATEGORY_PROMPTS = {
    'pothole': 'a photo of a pothole or damaged hole in an asphalt road',
    'garbage': 'a photo of litter, garbage, or rubbish piled up in a public place',
    'streetlight': 'a photo of a broken or nonworking streetlight',
    'water_leakage': 'a photo of a leaking water pipe or water pooling from a pipe',
    'graffiti': 'a photo of graffiti painted on a wall or public property',
    'broken_sidewalk': 'a photo of a cracked or broken concrete sidewalk',
    'illegal_dumping': 'a photo of bulky waste or construction debris illegally dumped in public',
    'drainage': 'a photo of a blocked storm drain or a flooded drainage channel',
    'traffic_signal': 'a photo of a broken traffic light or traffic signal',
    'other': 'a photo of a civic issue not described by the other categories',
}

DEFAULT_MODEL = 'openai/clip-vit-base-patch32'


class ClassifierUnavailableError(RuntimeError):
    """Raised when the local pretrained classifier cannot be loaded."""


class CivicAIClassifier:
    def __init__(self, model_name=None):
        self.model_name = model_name or os.environ.get(
            'CIVIC_CLIP_MODEL', DEFAULT_MODEL
        )
        self.model = None
        self.processor = None
        self._torch = None

    def _load_model(self):
        if self.model is not None:
            return

        try:
            import torch
            from transformers import CLIPModel, CLIPProcessor
        except ImportError as error:
            raise ClassifierUnavailableError(
                'Install the project requirements to enable AI image classification.'
            ) from error

        try:
            processor = CLIPProcessor.from_pretrained(self.model_name)
            model = CLIPModel.from_pretrained(self.model_name)
        except (OSError, ValueError) as error:
            raise ClassifierUnavailableError(
                f'Unable to load the local image model "{self.model_name}". '
                'Check the model ID, network access for its first download, '
                'or the local model cache.'
            ) from error

        model.to('cpu')
        model.eval()
        self.model = model
        self.processor = processor
        self._torch = torch

    def predict(self, image_path):
        """Return the best civic category and its relative model confidence."""
        self._load_model()

        with Image.open(image_path) as source:
            image = source.convert('RGB')

        categories = list(CATEGORY_PROMPTS)
        prompts = [CATEGORY_PROMPTS[category] for category in categories]
        inputs = self.processor(
            text=prompts,
            images=image,
            return_tensors='pt',
            padding=True
        )

        with self._torch.inference_mode():
            outputs = self.model(**inputs)

        probabilities = outputs.logits_per_image.softmax(dim=-1)[0]
        best_index = int(probabilities.argmax().item())
        confidence = round(float(probabilities[best_index].item()) * 100, 2)
        return categories[best_index], confidence

    def analyze_severity(self, image_path):
        """
        Analyze image to estimate severity (0-100) based on
        visual cues like size of damaged area, darkness, edge density.
        """
        img = cv2.imread(image_path)
        if img is None:
            return 30.0

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        edge_density = np.sum(edges > 0) / edges.size
        dark_ratio = np.sum(gray < 60) / gray.size
        texture_variance = np.std(gray) / 255.0

        severity = (edge_density * 45) + (dark_ratio * 35) + (texture_variance * 20)
        severity = min(100, max(10, severity * 100))
        return round(severity, 2)


# The model is loaded on the first AI classification request, not at app startup.
classifier = CivicAIClassifier()

"""
preprocessing.py - Image preprocessing pipeline.

Extracted verbatim from diagnostic_pipeline.ipynb:
  1. Resize to 224x224
  2. CLAHE lighting correction (LAB colour space)
  3. HSV background removal mask + morphological closing
Returns segmented RGB image ready for model inference.
"""
import io
import logging

import cv2
import numpy as np
from PIL import Image

from app.config import IMAGE_SIZE

logger = logging.getLogger(__name__)


def decode_image(image_bytes: bytes) -> np.ndarray:
    """Decode raw bytes to an RGB numpy array sized IMAGE_SIZE x IMAGE_SIZE."""
    try:
        pil = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        pil = pil.resize((IMAGE_SIZE, IMAGE_SIZE))
        return np.array(pil)
    except Exception as exc:
        raise ValueError(f"Cannot decode image: {exc}") from exc


def process_image(img_array_rgb: np.ndarray) -> np.ndarray:
    """
    Full preprocessing pipeline (identical to diagnostic_pipeline.ipynb):
      1. RGB -> BGR
      2. Resize to 224x224
      3. CLAHE brightness correction
      4. HSV leaf isolation mask
      5. Return as RGB
    """
    bgr = cv2.cvtColor(img_array_rgb, cv2.COLOR_RGB2BGR)
    bgr = cv2.resize(bgr, (IMAGE_SIZE, IMAGE_SIZE))

    # CLAHE on L channel
    lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8)).apply(l)
    bgr = cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)

    # HSV mask
    blurred = cv2.GaussianBlur(bgr, (5, 5), 0)
    hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array([10, 20, 20]), np.array([100, 255, 255]))
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    segmented = cv2.bitwise_and(bgr, bgr, mask=mask)

    return cv2.cvtColor(segmented, cv2.COLOR_BGR2RGB)


def draw_disease_contours(original_rgb: np.ndarray, processed_rgb: np.ndarray) -> np.ndarray:
    """Draw red contours on the original image highlighting detected leaf regions."""
    gray = cv2.cvtColor(processed_rgb, cv2.COLOR_RGB2GRAY)
    _, thresh = cv2.threshold(gray, 10, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contour_img = original_rgb.copy()
    cv2.drawContours(contour_img, contours, -1, (255, 0, 0), 3)
    return contour_img


def calculate_severity(processed_rgb: np.ndarray) -> float:
    """
    Severity = (non-zero pixels / total pixels) * 100 * 2.5, capped at 99.9.
    Matches the formula in diagnostic_pipeline.ipynb exactly.
    """
    gray = cv2.cvtColor(processed_rgb, cv2.COLOR_RGB2GRAY)
    disease_pixels = cv2.countNonZero(gray)
    total_pixels = IMAGE_SIZE * IMAGE_SIZE
    severity = (disease_pixels / total_pixels) * 100 * 2.5
    return min(float(severity), 99.9)

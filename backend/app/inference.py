"""
inference.py - Model inference logic.
"""
import logging
import time

import numpy as np

from app.config import CLASS_NAMES
from app.disease_info import get_disease_info
from app.model_loader import get_model
from app.preprocessing import calculate_severity, decode_image, draw_disease_contours, process_image
from app.schemas import PredictionResponse, TopPrediction

logger = logging.getLogger(__name__)


def _display_name(raw: str) -> str:
    return raw.replace("___", " - ").replace("_", " ")


def predict(image_bytes: bytes, filename: str = "image") -> PredictionResponse:
    """
    Full diagnostic pipeline:
      1. Decode image
      2. Preprocess (CLAHE + HSV mask)
      3. Run model inference
      4. Calculate severity
      5. Attach disease info
    """
    start = time.time()

    raw_rgb = decode_image(image_bytes)
    processed_rgb = process_image(raw_rgb)
    severity = calculate_severity(processed_rgb)

    model = get_model()
    tensor = np.expand_dims(processed_rgb, axis=0).astype(np.float32)
    predictions: np.ndarray = model.predict(tensor, verbose=0)[0]

    inference_ms = (time.time() - start) * 1000
    logger.info("Inference complete for '%s' in %.1f ms", filename, inference_ms)

    top3_idx = np.argsort(predictions)[-3:][::-1]
    top_3 = [
        TopPrediction(
            class_name=CLASS_NAMES[i],
            display_name=_display_name(CLASS_NAMES[i]),
            confidence=float(predictions[i]) * 100,
        )
        for i in top3_idx
    ]

    primary = CLASS_NAMES[top3_idx[0]]
    info = get_disease_info(primary)

    return PredictionResponse(
        predicted_disease=primary,
        display_name=_display_name(primary),
        confidence=float(predictions[top3_idx[0]]) * 100,
        is_healthy="healthy" in primary.lower(),
        severity=severity,
        top_3=top_3,
        description=info["description"],
        treatment=info["treatment"],
        prevention=info["prevention"],
        inference_time_ms=round(inference_ms, 2),
    )

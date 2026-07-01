"""
model_loader.py - Loads the Keras model ONCE at startup.

Local:  loads from backend/models/model.keras
Deploy: if model.keras is missing, downloads from Hugging Face Hub
        Set env var HF_MODEL_REPO to your HuggingFace repo ID, e.g.:
        HF_MODEL_REPO=yourusername/agrivision-model
"""
import logging
import os
from pathlib import Path

import keras

from app.config import MODEL_PATH

logger = logging.getLogger(__name__)

_model: keras.Model | None = None


def _download_model_if_needed() -> None:
    """Download model.keras from Hugging Face Hub if not present locally."""
    model_path = Path(MODEL_PATH)
    if model_path.exists():
        return

    hf_repo = os.environ.get("HF_MODEL_REPO", "")
    if not hf_repo:
        raise FileNotFoundError(
            f"Model not found at {model_path} and HF_MODEL_REPO env var is not set.\n"
            "Local: place model.keras in backend/models/\n"
            "Deploy: set HF_MODEL_REPO=username/repo-name on Render"
        )

    logger.info("Model not found locally. Downloading from HuggingFace: %s", hf_repo)
    try:
        from huggingface_hub import hf_hub_download
        model_path.parent.mkdir(parents=True, exist_ok=True)
        downloaded = hf_hub_download(
            repo_id=hf_repo,
            filename="model.keras",
            local_dir=str(model_path.parent),
        )
        logger.info("Model downloaded to: %s", downloaded)
    except ImportError:
        raise RuntimeError(
            "huggingface_hub is not installed. "
            "Add 'huggingface_hub' to requirements.txt for deployment."
        )
    except Exception as exc:
        raise RuntimeError(f"Failed to download model from HuggingFace: {exc}") from exc


def load_model() -> None:
    """Load model from disk (downloading from HuggingFace if needed)."""
    global _model
    _download_model_if_needed()
    model_path = Path(MODEL_PATH)
    logger.info("Loading model from %s ...", model_path)
    try:
        _model = keras.models.load_model(str(model_path))
        logger.info(
            "Model loaded. Input: %s  Output: %s",
            _model.input_shape, _model.output_shape,
        )
    except Exception as exc:
        raise RuntimeError(f"Failed to load model: {exc}") from exc


def get_model() -> keras.Model:
    if _model is None:
        raise RuntimeError("Model not loaded. Call load_model() at startup.")
    return _model


def is_model_loaded() -> bool:
    return _model is not None

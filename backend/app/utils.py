"""
utils.py - Shared utility helpers.
"""
import logging
import uuid
from pathlib import Path

from app.config import TEMP_DIR


def setup_logging(level: int = logging.INFO) -> None:
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def temp_file_path(suffix: str = ".jpg") -> Path:
    return TEMP_DIR / f"{uuid.uuid4().hex}{suffix}"


def cleanup_temp_files(*paths: Path) -> None:
    for p in paths:
        try:
            if p.exists():
                p.unlink()
        except OSError:
            pass


def validate_image_content_type(content_type: str) -> bool:
    allowed = {"image/jpeg", "image/png", "image/webp", "image/bmp", "image/tiff"}
    return content_type.lower() in allowed

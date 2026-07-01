"""
api.py - All HTTP calls to the FastAPI backend.

Local:  BASE_URL = http://127.0.0.1:8000
Deploy: set BACKEND_URL env var to your Render backend URL
        e.g. https://agrivision-backend.onrender.com
"""
import json
import logging
import os
from typing import Any

import requests

logger = logging.getLogger(__name__)

# Local default; overridden by BACKEND_URL env var on deployment
BASE_URL = os.environ.get("BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")
TIMEOUT = 120


class APIError(Exception):
    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


def health_check() -> dict[str, Any]:
    try:
        r = requests.get(f"{BASE_URL}/health", timeout=10)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        raise APIError("Cannot connect to backend. Is it running?")
    except requests.exceptions.HTTPError as exc:
        raise APIError(str(exc), status_code=exc.response.status_code)


def predict(image_bytes: bytes, filename: str) -> dict[str, Any]:
    try:
        r = requests.post(
            f"{BASE_URL}/predict",
            files={"file": (filename, image_bytes, "image/jpeg")},
            timeout=TIMEOUT,
        )
        if r.status_code == 415:
            raise APIError("Unsupported file type. Please upload JPEG or PNG.")
        if r.status_code == 422:
            raise APIError(f"Image processing error: {r.json().get('detail', '')}", 422)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        raise APIError("Cannot connect to backend. Is it running?")
    except requests.exceptions.Timeout:
        raise APIError("Request timed out. The server may be cold-starting — try again.")
    except requests.exceptions.HTTPError as exc:
        raise APIError(str(exc), status_code=exc.response.status_code)


def generate_report(image_bytes: bytes, filename: str, result: dict[str, Any]) -> bytes:
    try:
        r = requests.post(
            f"{BASE_URL}/generate-report",
            files={
                "file": (filename, image_bytes, "image/jpeg"),
                "report_data": (None, json.dumps(result), "text/plain"),
            },
            timeout=TIMEOUT,
        )
        if r.status_code == 422:
            raise APIError(f"Report error: {r.json().get('detail', '')}", 422)
        r.raise_for_status()
        return r.content
    except requests.exceptions.ConnectionError:
        raise APIError("Cannot connect to backend. Is it running?")
    except requests.exceptions.Timeout:
        raise APIError("Request timed out during PDF generation.")
    except requests.exceptions.HTTPError as exc:
        raise APIError(str(exc), status_code=exc.response.status_code)

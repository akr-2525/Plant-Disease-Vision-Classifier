"""
schemas.py - Pydantic request/response models.
"""
from pydantic import BaseModel, Field


class TopPrediction(BaseModel):
    class_name: str
    display_name: str
    confidence: float


class PredictionResponse(BaseModel):
    predicted_disease: str
    display_name: str
    confidence: float
    is_healthy: bool
    severity: float
    top_3: list[TopPrediction]
    description: str
    treatment: list[str]
    prevention: str
    inference_time_ms: float


class ReportRequest(BaseModel):
    filename: str
    predicted_disease: str
    display_name: str
    confidence: float
    severity: float
    top_3: list[TopPrediction]
    description: str
    treatment: list[str]
    prevention: str
    inference_time_ms: float


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool

"""
routes.py - FastAPI route definitions.

GET  /health          - liveness + model status
POST /predict         - upload image -> full diagnosis
POST /generate-report - upload image + result -> PDF download
"""
import json
import logging

from fastapi import APIRouter, File, HTTPException, UploadFile, status
from fastapi.responses import Response

from app.inference import predict
from app.model_loader import is_model_loaded
from app.pdf_generator import generate_pdf
from app.schemas import HealthResponse, PredictionResponse, ReportRequest
from app.utils import validate_image_content_type

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["System"])
def health_check() -> HealthResponse:
    return HealthResponse(status="ok", model_loaded=is_model_loaded())


@router.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
async def predict_disease(
    file: UploadFile = File(...),
) -> PredictionResponse:
    if file.content_type and not validate_image_content_type(file.content_type):
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=f"Unsupported file type '{file.content_type}'. Upload JPEG, PNG, WebP or BMP.",
        )
    image_bytes = await file.read()
    if not image_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    try:
        return predict(image_bytes, filename=file.filename or "upload")
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=f"Image processing failed: {exc}")
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@router.post("/generate-report", tags=["Report"],
             responses={200: {"content": {"application/pdf": {}}}})
async def generate_report(
    file: UploadFile = File(...),
    report_data: str = File(...),
) -> Response:
    try:
        report = ReportRequest.model_validate(json.loads(report_data))
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Invalid report data: {exc}")

    image_bytes = await file.read()
    if not image_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    try:
        pdf_bytes = generate_pdf(report, image_bytes)
    except Exception as exc:
        logger.exception("PDF generation error")
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {exc}")

    safe_name = (file.filename or "report").rsplit(".", 1)[0]
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="AgriVision_Report_{safe_name}.pdf"'},
    )

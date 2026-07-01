"""
main.py - FastAPI application entry point.

Run from the backend/ directory:
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.model_loader import load_model
from app.routes import router
from app.utils import setup_logging

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting AgriVision backend ...")
    load_model()
    logger.info("Backend ready.")
    yield
    logger.info("Shutting down.")


app = FastAPI(
    title="AgriVision API",
    description="Plant disease detection powered by EfficientNet.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

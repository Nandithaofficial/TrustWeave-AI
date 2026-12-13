
from datetime import datetime, timezone

from fastapi import APIRouter

from backend.app.schemas.health import HealthResponse
from backend.app.core.logger import logger

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    logger.info("Health check endpoint accessed")
    return {
        "status": "healthy",
        "project": "TrustWeave AI",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

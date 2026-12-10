
from datetime import datetime, timezone

from fastapi import APIRouter

from backend.app.schemas.health import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    return {
        "status": "healthy",
        "project": "TrustWeave AI",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

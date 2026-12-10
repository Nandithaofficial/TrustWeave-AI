
from fastapi import FastAPI

from backend.app.core.config import settings
from backend.app.api.routes.health import router as health_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION
)


@app.get("/")
def root():
    return {
        "project": settings.PROJECT_NAME,
        "message": "Welcome to TrustWeave AI!",
        "status": "running"
    }


app.include_router(health_router)

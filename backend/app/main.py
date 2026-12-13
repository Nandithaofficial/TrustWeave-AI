
from fastapi import FastAPI

from backend.app.core.config import settings
from backend.app.api.routes.health import router as health_router

from fastapi import Request
from fastapi.responses import JSONResponse
from backend.app.core.exceptions import TrustWeaveException
from backend.app.core.logger import logger


app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION
)
logger.info("TrustWeave AI application initialized")
@app.get("/")
def root():
    logger.info("Root endpoint accessed")

    return {
        "project": settings.PROJECT_NAME,
        "message": "Welcome to TrustWeave AI!",
        "status": "running"
    }
@app.exception_handler(TrustWeaveException)
async def trustweave_exception_handler(
    request: Request,
    exc: TrustWeaveException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.message
        }
    )


@app.get("/")
def root():
    return {
        "project": settings.PROJECT_NAME,
        "message": "Welcome to TrustWeave AI!",
        "status": "running"
    }


app.include_router(health_router)

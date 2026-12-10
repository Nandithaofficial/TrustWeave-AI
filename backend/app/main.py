
from fastapi import FastAPI
from datetime import datetime, timezone

# Create the FastAPI application
app = FastAPI(
    title="TrustWeave AI",
    description="Hybrid, Evidence-Driven Enterprise Intelligence Platform",
    version="0.1.0"
)


# Root endpoint
@app.get("/")
def root():
    return {
        "project": "TrustWeave AI",
        "message": "Welcome to TrustWeave AI!",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "TrustWeave AI",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

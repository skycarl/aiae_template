"""Health check endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/healthz")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@router.get("/readyz")
async def readiness_check():
    """Readiness check endpoint."""
    # In production, you might check database connectivity here
    return {"status": "ready"}

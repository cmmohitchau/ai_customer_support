from datetime import datetime, timezone

from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("")
async def health_check() -> dict[str, str]:
    """Basic health check endpoint.

    Returns current server time and status.  Useful for load-balancer
    probes and monitoring dashboards.
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": "0.1.0",
    }


@router.get("/ready")
async def readiness_check() -> dict[str , str]:
    """Readiness probe — signals the app is ready to serve traffic.

    Extend this later to check downstream dependencies (database,
    vector store, LLM provider) before reporting ready.
    """
    return {"status": "ready"}
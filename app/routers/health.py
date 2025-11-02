from fastapi import APIRouter
from app.models.health import HealthResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """
    Health check endpoint to verify the API is running
    
    Returns:
        HealthResponse: Status and message indicating service health
    """
    return HealthResponse(
        status="healthy",
        message="Service is running normally"
    )


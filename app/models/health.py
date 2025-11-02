from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Health check response model"""
    status: str
    message: str

    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "message": "Service is running normally"
            }
        }


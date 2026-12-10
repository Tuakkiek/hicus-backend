
from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "hicus-backend"
    }


@router.get("/info")
def get_info():
    settings = get_settings()

    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "description": settings.app_description,
        "slogan": settings.app_slogan
    }

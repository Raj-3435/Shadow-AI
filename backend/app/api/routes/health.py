from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings

router = APIRouter()


@router.get("/health", tags=["Health"])
async def health_check(
    settings: Annotated[Settings, Depends(get_settings)],
):
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
    }

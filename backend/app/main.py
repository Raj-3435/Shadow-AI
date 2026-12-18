from fastapi import FastAPI

from app.api.routes import health
from app.core.config import get_settings
from app.core.exceptions import unexpected_exception_handler
from app.core.lifespan import lifespan

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Enterprise Knowledge & Intelligence Platform",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
    exception_handlers={
        Exception: unexpected_exception_handler,
    },
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to SHADOW AI",
        "status": "running",
    }


app.include_router(health.router, prefix="/api/v1")

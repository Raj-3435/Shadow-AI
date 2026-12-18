import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import get_settings
from app.core.logging_config import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()

    configure_logging(settings.log_level)

    logger = logging.getLogger(__name__)

    logger.info("SHADOW AI application starting up")

    yield

    logger.info("SHADOW AI application shutting down")

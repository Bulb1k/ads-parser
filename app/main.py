from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from loguru import logger

from app.api import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app.services.scheduler import start_scheduler


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    scheduler = start_scheduler()
    logger.info("Scheduler started")
    yield
    scheduler.shutdown()
    await engine.dispose()


def start_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        lifespan=lifespan,
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        swagger_ui_parameters={"syntaxHighlight": {"theme": "obsidian"}},
    )

    app.debug = settings.DEBUG
    from app.core.logging import setup_app_logging
    setup_app_logging(debug=app.debug)

    app.include_router(api_router)

    return app


app = start_app()
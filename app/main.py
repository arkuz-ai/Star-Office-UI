from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.dashboard.routes import router as dashboard_router
from app.routes.health import router as health_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name)
    app.mount("/static", StaticFiles(directory=str(settings.static_dir)), name="static")
    app.include_router(health_router)
    app.include_router(dashboard_router)
    return app


app = create_app()


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .settings import settings
from .db.session import init_db
from .api.health import router as health_router
from .api.resume import router as resume_router, legacy_router as resume_legacy_router
from .api.leads import router as leads_router
from .api.events import router as events_router
from .api.automations import router as automations_router

def create_app() -> FastAPI:
    init_db()

    app = FastAPI(
        title="Goran Portfolio API",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # CORS: lock down in prod
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"] if settings.app_env != "prod" else [],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health_router)
    app.include_router(resume_router)
    app.include_router(resume_legacy_router)
    app.include_router(leads_router)
    app.include_router(events_router)
    app.include_router(automations_router)

    return app

app = create_app()

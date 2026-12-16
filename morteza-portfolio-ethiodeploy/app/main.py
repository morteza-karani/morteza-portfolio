"""FastAPI application entry point.

Serves the REST API under /api and the static frontend (frontend/ folder)
from the root path, so a single `python run.py` runs the whole site.
"""

import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .config import settings
from .database import engine
from .routers import admin, contact, content, health
from .seed import init_db

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(name)s: %(message)s")
logger = logging.getLogger("portfolio")

BASE_DIR = Path(__file__).resolve().parent.parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    if settings.is_default_admin_key:
        logger.warning(
            "ADMIN_KEY is still the default value. "
            "Set a long random ADMIN_KEY in .env before going live!"
        )
    if not settings.smtp_configured:
        logger.info("SMTP notification is disabled (SMTP_HOST/NOTIFY_TO not set).")
    yield
    await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description=(
        "REST API for the Morteza Karani portfolio website: "
        "contact-form handling, content endpoints and message management."
    ),
    lifespan=lifespan,
)

# --- CORS -------------------------------------------------------------------
origins = settings.cors_origin_list
if "*" in origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# --- API routes ---------------------------------------------------------------
api = settings.api_prefix
app.include_router(health.router, prefix=api, tags=["Health"])
app.include_router(content.router, prefix=api, tags=["Content"])
app.include_router(contact.router, prefix=api, tags=["Contact"])
app.include_router(admin.router, prefix=f"{api}/admin", tags=["Admin"])

# --- Static frontend (mounted last, so /api routes take precedence) -----------
frontend_dir = BASE_DIR / "frontend"
if frontend_dir.is_dir():
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
else:
    logger.info("frontend/ folder not found — running in API-only mode.")

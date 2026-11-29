
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import get_settings
from core.logging import setup_logging
from schemas.system import HealthResponse, RootResponse, StatusResponse

settings = get_settings()
setup_logging(settings.log_level)
logger = logging.getLogger("taal")

tags_metadata = [
    {"name": "system", "description": "Server liveness and connection status."},
]

app = FastAPI(
    title="Taal API",
    description="Local-first AI DJ backend",
    version=settings.app_version,
    openapi_tags=tags_metadata,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_model=RootResponse, tags=["system"], summary="Root")
def root() -> RootResponse:
    return RootResponse(app=settings.app_name, status="running")


@app.get("/health", response_model=HealthResponse, tags=["system"], summary="Health check")
def health() -> HealthResponse:
    return HealthResponse(status="healthy")


@app.get(
    "/api/status",
    response_model=StatusResponse,
    tags=["system"],
    summary="Backend connection status",
)
def api_status() -> StatusResponse:
    """Used by the frontend to confirm it can reach the backend."""
    return StatusResponse(
        app=settings.app_name,
        backend="connected",
        version=settings.app_version,
        message="Server is running successfully",
    )

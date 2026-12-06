"""Create a FastAPI app with standard middleware and health probes."""
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .health import router as health_router


def create_app(title: str, version: str = "0.1.0") -> FastAPI:
    app = FastAPI(title=title, version=version)
    origins = [origin.strip() for origin in os.getenv("CORS_ALLOW_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",") if origin.strip()]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health_router)
    return app

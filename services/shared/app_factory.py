"""Create a FastAPI app with standard middleware and health probes."""
import os
from fastapi import FastAPI
from .health import router as health_router


def create_app(title: str, version: str = "0.1.0") -> FastAPI:
    app = FastAPI(title=title, version=version)
    app.include_router(health_router)
    return app

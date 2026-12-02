"""M1 API Gateway: the sole public HTTP entry point."""

from fastapi import FastAPI

from services.m1_gateway.routes import router
from services.shared.health import router as health_router

app = FastAPI(title="M1 API Gateway", version="0.2.0")
app.include_router(health_router)
app.include_router(router)

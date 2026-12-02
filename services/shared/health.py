"""Reusable /health and /ready router included by every service."""
from fastapi import APIRouter

router = APIRouter(tags=["ops"])


@router.get("/health")
async def liveness():
    return {"status": "ok"}


@router.get("/ready")
async def readiness():
    return {"status": "ready"}

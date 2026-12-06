"""M1 API Gateway: the sole public HTTP entry point."""

from services.m1_gateway.routes import router
from services.shared.app_factory import create_app

app = create_app("M1 API Gateway", version="0.2.0")
app.include_router(router)

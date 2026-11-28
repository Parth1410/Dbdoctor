from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.endpoints import health

app = FastAPI(
    title="DBDoctor",
    description="PostgreSQL performance monitoring and diagnosis platform",
    version="0.1.0",
)

app.include_router(health.router, prefix="/api/v1")
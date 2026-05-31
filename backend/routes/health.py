from datetime import UTC, datetime

from fastapi import APIRouter, Request
from pydantic import BaseModel, Field

router = APIRouter()


class HealthResponse(BaseModel):
    status: str = Field(pattern="^(ok|degraded)$")
    service: str
    environment: str
    checked_at: datetime


@router.get("/healthz", response_model=HealthResponse)
async def healthz(request: Request) -> HealthResponse:
    settings = request.app.state.settings
    return HealthResponse(
        status="ok",
        service=settings.service_name,
        environment=settings.environment,
        checked_at=datetime.now(tz=UTC),
    )


@router.get("/readyz", response_model=HealthResponse)
async def readyz(request: Request) -> HealthResponse:
    settings = request.app.state.settings
    return HealthResponse(
        status="ok",
        service=settings.service_name,
        environment=settings.environment,
        checked_at=datetime.now(tz=UTC),
    )

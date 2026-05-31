from importlib import import_module
from typing import Protocol, cast

from fastapi import FastAPI

from backend.config import Settings, get_settings
from backend.log_config import configure_logging
from backend.middleware import CorrelationIdMiddleware
from backend.routes.health import router as health_router
from backend.routes.metrics import router as metrics_router


class FastAPIInstrumentorProtocol(Protocol):
    @staticmethod
    def instrument_app(app: FastAPI) -> None: ...


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved = settings or get_settings()
    configure_logging(resolved)
    app = FastAPI(
        title="Enterprise PQC Crypto-Agility Platform API",
        version="0.1.0",
        docs_url="/docs" if resolved.enable_openapi_docs else None,
        redoc_url="/redoc" if resolved.enable_openapi_docs else None,
        openapi_url="/openapi.json" if resolved.enable_openapi_docs else None,
    )
    app.state.settings = resolved
    app.add_middleware(CorrelationIdMiddleware)
    app.include_router(health_router, tags=["health"])
    app.include_router(metrics_router, tags=["metrics"])
    fastapi_instrumentation = import_module("opentelemetry.instrumentation.fastapi")
    instrumentor = cast(
        FastAPIInstrumentorProtocol,
        fastapi_instrumentation.__dict__["FastAPIInstrumentor"],
    )
    instrumentor.instrument_app(app)
    return app

"""Entry point for the Banking Fraud Rule Engine API service."""

from datetime import datetime, timezone
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Schema representing the service health check response."""

    status: Literal["ok"] = Field(
        default="ok",
        description="Current operational status of the service.",
    )
    service: str = Field(
        default="banking-fraud-rule-engine",
        description="Registered name of the API service.",
    )
    version: str = Field(
        default="0.1.0",
        description="Current API version.",
    )
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp when the health check was generated.",
    )


app = FastAPI(
    title="Banking Fraud Rule Engine",
    description="API service for evaluating banking transactions against fraud detection rules.",
    version="0.1.0",
)


@app.get("/health", response_model=HealthResponse, tags=["Health"])
def health_check() -> HealthResponse:
    """Return the operational health status of the API service."""
    return HealthResponse()

from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
    timestamp: datetime


app = FastAPI(
    title="KAMPUZEN API",
    version="0.1.0",
    description="Versioned API foundation for the KAMPUZEN digital campus.",
)


@app.get("/api/v1/health", response_model=HealthResponse, tags=["system"])
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="kampuzen-api",
        version="0.1.0",
        timestamp=datetime.now(timezone.utc),
    )

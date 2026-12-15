from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .config import get_settings
from .routers import auth, identity, messages, profiles, universities

settings = get_settings()


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str
    timestamp: datetime


app = FastAPI(
    title="KAMPUZEN API",
    version=settings.api_version,
    description="Versioned API foundation for the KAMPUZEN digital campus.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(universities.router)
app.include_router(identity.router)
app.include_router(profiles.router)
app.include_router(messages.router)


@app.get("/api/v1/health", response_model=HealthResponse, tags=["system"])
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="kampuzen-api",
        version=settings.api_version,
        timestamp=datetime.now(timezone.utc),
    )

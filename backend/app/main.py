"""Kiln API entry point."""
from fastapi import FastAPI, HTTPException
from psycopg import OperationalError, connect

from app.settings import settings

app = FastAPI(
    title="Kiln API",
    description="API for reliable data ingestion, quality, and business intelligence.",
    version="0.1.0",
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    """Liveness check; does not depend on external services."""
    return {"status": "ok", "service": "kiln-api"}


@app.get("/ready", tags=["operations"])
def readiness() -> dict[str, str]:
    """Readiness check that verifies PostgreSQL connectivity."""
    try:
        with connect(settings.database_url, connect_timeout=3) as connection:
            connection.execute("SELECT 1")
    except (OperationalError, OSError) as exc:
        raise HTTPException(status_code=503, detail="Database is unavailable") from exc

    return {"status": "ready", "database": "connected"}

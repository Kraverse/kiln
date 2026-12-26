"""Environment-backed application settings."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql://kiln:change-this-local-password@localhost:5432/kiln",
    )


settings = Settings()

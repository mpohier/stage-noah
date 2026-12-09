"""Application configuration loaded from environment variables."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Config:
    """Service and HTTP server configuration."""

    service_name: str
    service_version: str
    web_host: str
    web_port: int

    @classmethod
    def from_env(cls) -> "Config":
        """Build a Config instance from environment variables."""
        return cls(
            service_name=os.getenv("SERVICE_NAME", "dev-stage-noah"),
            service_version=os.getenv("SERVICE_VERSION", "0.1.0"),
            web_host=os.getenv("WEB_HOST", "127.0.0.1"),
            web_port=int(os.getenv("WEB_PORT", "8080")),
        )


config = Config.from_env()

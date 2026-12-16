"""Application settings loaded from environment variables / .env file."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

DEFAULT_ADMIN_KEY = "change-this-to-a-long-random-secret"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Core ---
    app_name: str = "Morteza Portfolio API"
    api_prefix: str = "/api"
    admin_key: str = DEFAULT_ADMIN_KEY

    # --- Database (SQLite by default, zero external services) ---
    database_url: str = "sqlite+aiosqlite:///./portfolio.db"

    # --- CORS: comma-separated origins, or "*" to allow all ---
    cors_origins: str = "*"

    # --- Contact form rate limiting (per client IP, in-memory sliding window) ---
    rate_limit_requests: int = 5
    rate_limit_window_seconds: int = 600

    # --- Default site contact info (editable later via the admin API) ---
    site_email: str = "hello@example.com"
    site_whatsapp: str = ""

    # --- Set to 1 when running behind nginx / a reverse proxy,
    #     so X-Forwarded-For / X-Real-IP are used for rate limiting ---
    trust_proxy_headers: bool = False

    # --- Optional SMTP notification when a new contact message arrives ---
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_starttls: bool = True
    notify_from: str = ""
    notify_to: str = ""

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def smtp_configured(self) -> bool:
        return bool(self.smtp_host and self.notify_to)

    @property
    def is_default_admin_key(self) -> bool:
        return self.admin_key == DEFAULT_ADMIN_KEY


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

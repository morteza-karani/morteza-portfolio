"""Async SQLAlchemy engine, session factory and helpers."""

from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from .config import settings


class Base(DeclarativeBase):
    """Declarative base for all ORM models."""


# EthioDeploy injects DATABASE_URL using postgres://. SQLAlchemy's async
# engine needs the asyncpg dialect, so normalize the URL before connecting.
database_url = settings.database_url
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql+asyncpg://", 1)
elif database_url.startswith("postgresql://"):
    database_url = database_url.replace("postgresql://", "postgresql+asyncpg://", 1)

engine = create_async_engine(database_url, echo=False)

SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def get_session() -> AsyncIterator[AsyncSession]:
    """FastAPI dependency that provides a request-scoped session."""
    async with SessionLocal() as session:
        yield session


async def get_setting(session: AsyncSession, key: str, default: str = "") -> str:
    """Read a value from the site_settings table with a fallback default."""
    from .models import SiteSetting  # imported here to avoid a circular import

    obj = await session.get(SiteSetting, key)
    return obj.value if obj is not None else default


async def set_setting(session: AsyncSession, key: str, value: str) -> None:
    """Insert or update a value in the site_settings table."""
    from .models import SiteSetting

    obj = await session.get(SiteSetting, key)
    if obj is None:
        session.add(SiteSetting(key=key, value=value))
    else:
        obj.value = value

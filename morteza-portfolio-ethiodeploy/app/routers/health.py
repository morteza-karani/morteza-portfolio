"""Health / readiness endpoint."""

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_session

router = APIRouter()


@router.get("/health", summary="Service health check")
async def health(session: AsyncSession = Depends(get_session)) -> JSONResponse:
    try:
        await session.execute(text("SELECT 1"))
        database = "ok"
        status_code = status.HTTP_200_OK
    except Exception:  # noqa: BLE001 — report a degraded state instead of crashing
        database = "error"
        status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return JSONResponse(
        status_code=status_code,
        content={
            "status": "ok" if database == "ok" else "degraded",
            "database": database,
            "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        },
    )

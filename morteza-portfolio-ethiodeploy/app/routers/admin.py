"""Admin endpoints (protected by the X-Admin-Key header).

Read/manage contact messages, view stats and edit the public site config.
"""

from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..config import settings
from ..database import get_session, get_setting, set_setting
from ..models import ContactMessage
from ..schemas import (
    DeletedOut,
    MessageOut,
    MessagePage,
    MessageUpdate,
    SiteConfigOut,
    SiteConfigUpdate,
    StatsOut,
)
from ..security import require_admin_key

router = APIRouter(dependencies=[Depends(require_admin_key)])


async def _get_message_or_404(session: AsyncSession, message_id: int) -> ContactMessage:
    message = await session.get(ContactMessage, message_id)
    if message is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Message {message_id} not found.",
        )
    return message


@router.get("/messages", response_model=MessagePage, summary="List contact messages")
async def list_messages(
    unread: bool | None = Query(default=None, description="Filter: only unread"),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    session: AsyncSession = Depends(get_session),
) -> MessagePage:
    query = select(ContactMessage)
    if unread:
        query = query.where(ContactMessage.is_read.is_(False))

    total = await session.scalar(
        select(func.count()).select_from(ContactMessage)
    )
    unread_count = await session.scalar(
        select(func.count()).select_from(ContactMessage).where(
            ContactMessage.is_read.is_(False)
        )
    )
    result = await session.execute(
        query.order_by(ContactMessage.created_at.desc()).limit(limit).offset(offset)
    )
    return MessagePage(
        total=total or 0,
        unread=unread_count or 0,
        limit=limit,
        offset=offset,
        items=[MessageOut.model_validate(m) for m in result.scalars().all()],
    )


@router.get("/messages/{message_id}", response_model=MessageOut, summary="Get one message")
async def get_message(
    message_id: int, session: AsyncSession = Depends(get_session)
) -> MessageOut:
    return MessageOut.model_validate(await _get_message_or_404(session, message_id))


@router.patch(
    "/messages/{message_id}", response_model=MessageOut, summary="Mark read / unread"
)
async def update_message(
    message_id: int,
    payload: MessageUpdate,
    session: AsyncSession = Depends(get_session),
) -> MessageOut:
    message = await _get_message_or_404(session, message_id)
    message.is_read = payload.is_read
    await session.commit()
    await session.refresh(message)
    return MessageOut.model_validate(message)


@router.delete(
    "/messages/{message_id}",
    response_model=DeletedOut,
    summary="Delete a message",
)
async def delete_message(
    message_id: int, session: AsyncSession = Depends(get_session)
) -> DeletedOut:
    message = await _get_message_or_404(session, message_id)
    await session.delete(message)
    await session.commit()
    return DeletedOut(detail=f"Message {message_id} deleted.")


@router.get("/stats", response_model=StatsOut, summary="Message statistics")
async def stats(session: AsyncSession = Depends(get_session)) -> StatsOut:
    total = await session.scalar(select(func.count()).select_from(ContactMessage))
    unread = await session.scalar(
        select(func.count())
        .select_from(ContactMessage)
        .where(ContactMessage.is_read.is_(False))
    )
    week_ago = datetime.now(timezone.utc) - timedelta(days=7)
    recent = await session.scalar(
        select(func.count())
        .select_from(ContactMessage)
        .where(ContactMessage.created_at >= week_ago)
    )
    return StatsOut(
        total_messages=total or 0,
        unread_messages=unread or 0,
        last_7_days=recent or 0,
    )


@router.put("/site-config", response_model=SiteConfigOut, summary="Update site config")
async def update_site_config(
    payload: SiteConfigUpdate, session: AsyncSession = Depends(get_session)
) -> SiteConfigOut:
    if payload.email is not None:
        await set_setting(session, "contact_email", payload.email.lower())
    if payload.whatsapp is not None:
        await set_setting(session, "whatsapp", payload.whatsapp.strip())

    await session.commit()
    return SiteConfigOut(
        email=await get_setting(session, "contact_email", settings.site_email),
        whatsapp=await get_setting(session, "whatsapp", settings.site_whatsapp),
    )

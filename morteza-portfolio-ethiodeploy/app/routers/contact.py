"""Public contact-form endpoint (stores messages, optional email notification)."""

import uuid

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..config import settings
from ..database import get_session
from ..models import ContactMessage
from ..notifications import send_contact_notification
from ..schemas import ContactMessageCreate, ContactMessageCreated
from ..security import contact_limiter, get_client_ip, hash_ip

router = APIRouter()


def _make_reference() -> str:
    return f"MSG-{uuid.uuid4().hex[:8].upper()}"


@router.post(
    "/contact",
    response_model=ContactMessageCreated,
    status_code=status.HTTP_201_CREATED,
    summary="Submit the site contact form",
)
async def submit_contact(
    payload: ContactMessageCreate,
    request: Request,
    background: BackgroundTasks,
    session: AsyncSession = Depends(get_session),
) -> ContactMessageCreated:
    """Store a new contact message. Rate limited per client IP."""
    ip = get_client_ip(request)
    key = hash_ip(ip)
    if not contact_limiter.allow(key):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many messages. Please try again later.",
            headers={"Retry-After": str(settings.rate_limit_window_seconds)},
        )

    message = ContactMessage(
        reference=_make_reference(),
        name=payload.name.strip(),
        email=payload.email.lower(),
        service=payload.service.strip(),
        message=payload.message.strip(),
        lang=payload.lang,
        ip_hash=key,
        user_agent=(request.headers.get("user-agent") or "")[:300],
    )
    session.add(message)
    await session.commit()
    await session.refresh(message)

    if settings.smtp_configured:
        # Sent after the response; a failure here never breaks the request.
        background.add_task(
            send_contact_notification,
            message.reference,
            message.name,
            message.email,
            message.service,
            message.message,
        )

    return ContactMessageCreated(
        reference=message.reference,
        detail="Your message has been received. Thank you!",
    )

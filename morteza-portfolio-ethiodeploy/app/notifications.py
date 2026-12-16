"""Optional email notification when a new contact message arrives.

Uses the standard library (smtplib) inside a worker thread, so no extra
dependency is required. Configure the SMTP_* variables in .env to enable;
when unconfigured this module is a no-op and the message is only stored.
"""

import asyncio
import logging
import smtplib
from email.message import EmailMessage

from .config import settings

logger = logging.getLogger("portfolio.notifications")


def _build_email(reference: str, name: str, email: str, service: str, message: str) -> EmailMessage:
    msg = EmailMessage()
    msg["Subject"] = f"New contact message {reference} — {name}"
    msg["From"] = settings.notify_from or settings.smtp_user
    msg["To"] = settings.notify_to
    msg["Reply-To"] = email
    msg.set_content(
        f"New message from the portfolio contact form.\n\n"
        f"Reference: {reference}\n"
        f"Name:      {name}\n"
        f"Email:     {email}\n"
        f"Service:   {service}\n"
        f"Time (UTC): {__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(timespec='seconds')}\n"
        f"\n-------------------------\n\n{message}\n"
    )
    return msg


def _send_sync(msg: EmailMessage) -> None:
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=15) as server:
        if settings.smtp_starttls:
            server.starttls()
        if settings.smtp_user and settings.smtp_password:
            server.login(settings.smtp_user, settings.smtp_password)
        server.send_message(msg)


async def send_contact_notification(
    reference: str, name: str, email: str, service: str, message: str
) -> bool:
    """Send the notification email. Returns False (and never raises) on failure."""
    if not settings.smtp_configured:
        return False
    try:
        msg = _build_email(reference, name, email, service, message)
        await asyncio.to_thread(_send_sync, msg)
        return True
    except Exception:  # noqa: BLE001 — notification failures must never break the API
        logger.exception("Failed to send contact notification email for %s", reference)
        return False

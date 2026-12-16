"""Admin key auth, client-IP helpers and a small in-memory rate limiter."""

import hashlib
import time
from collections import deque

from fastapi import Header, HTTPException, Request, status

from .config import settings

MAX_TRACKED_KEYS = 10_000  # safety cap for the in-memory limiter


async def require_admin_key(
    x_admin_key: str | None = Header(default=None, alias="X-Admin-Key"),
) -> str:
    """FastAPI dependency: protects admin routes with the X-Admin-Key header."""
    if not x_admin_key or x_admin_key != settings.admin_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing X-Admin-Key header.",
        )
    return x_admin_key


def get_client_ip(request: Request) -> str:
    """Best-effort client IP; honours proxy headers only when TRUST_PROXY_HEADERS=1."""
    if settings.trust_proxy_headers:
        forwarded = request.headers.get("x-forwarded-for")
        if forwarded:
            return forwarded.split(",")[0].strip()
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip.strip()
    return request.client.host if request.client else "unknown"


def hash_ip(ip: str) -> str:
    """SHA-256 of the IP so raw addresses are never stored."""
    return hashlib.sha256(ip.encode("utf-8")).hexdigest()


class SlidingWindowRateLimiter:
    """Simple in-memory sliding-window limiter, good enough for a portfolio site.

    For multi-instance deployments replace it with a Redis-backed limiter.
    """

    def __init__(self, max_requests: int, window_seconds: float) -> None:
        self.max_requests = max_requests
        self.window = window_seconds
        self._hits: dict[str, deque[float]] = {}

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        queue = self._hits.setdefault(key, deque())
        while queue and now - queue[0] > self.window:
            queue.popleft()
        if len(queue) >= self.max_requests:
            return False
        queue.append(now)
        if len(self._hits) > MAX_TRACKED_KEYS:  # prune stale keys occasionally
            self._hits = {
                k: q for k, q in self._hits.items() if q and now - q[-1] <= self.window
            }
        return True


contact_limiter = SlidingWindowRateLimiter(
    settings.rate_limit_requests, settings.rate_limit_window_seconds
)

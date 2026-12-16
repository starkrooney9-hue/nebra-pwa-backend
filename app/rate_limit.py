from collections import defaultdict
import time
from fastapi import HTTPException, Request, status


class RateLimiter:
    def __init__(self, max_requests: int = 60, window_seconds: int = 60) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, list[float]] = defaultdict(list)

    def check(self, request: Request) -> None:
        client_host = request.client.host if request.client else "unknown"
        now = time.monotonic()
        cutoff = now - self.window_seconds

        recent = [ts for ts in self._hits[client_host] if ts > cutoff]
        if len(recent) >= self.max_requests:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded. Please try again shortly.",
            )

        recent.append(now)
        self._hits[client_host] = recent


rate_limiter = RateLimiter()

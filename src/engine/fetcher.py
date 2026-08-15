import httpx
import structlog
from src.core.config import settings
from src.core.exceptions import IngestionBaseException

logger = structlog.get_logger(__name__)


class AsyncWebFetcher:
    """Production-grade asynchronous web fetcher with retry mechanism."""

    def __init__(self, timeout: int = settings.DEFAULT_TIMEOUT):
        self.timeout = timeout
        self.headers = {
            "User-Agent": settings.USER_AGENT,
            "Accept-Language": "en-US,en;q=0.9",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }

    async def fetch_html(self, url: str) -> str:
        """Fetches raw HTML with timeout management and status validation."""
        async with httpx.AsyncClient(
            headers=self.headers, 
            timeout=self.timeout, 
            follow_redirects=True
        ) as client:
            for attempt in range(1, settings.MAX_RETRIES + 1):
                try:
                    logger.info("fetching_url", url=url, attempt=attempt)
                    response = await client.get(url)
                    response.raise_for_status()
                    return response.text
                except httpx.HTTPStatusError as exc:
                    logger.warning("http_status_error", status_code=exc.response.status_code, url=url)
                    if exc.response.status_code in [403, 429]:
                        raise IngestionBaseException(
                            f"Access denied or rate limited (HTTP {exc.response.status_code})",
                            context={"status": exc.response.status_code}
                        )
                except (httpx.ConnectError, httpx.TimeoutException) as exc:
                    logger.warning("connection_failed", error=str(exc), attempt=attempt)
                    if attempt == settings.MAX_RETRIES:
                        raise IngestionBaseException(f"Failed to fetch {url} after {settings.MAX_RETRIES} attempts.")
            
            raise IngestionBaseException(f"Unexpected fetch failure for {url}")
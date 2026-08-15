import time
from bs4 import BeautifulSoup
import structlog
from src.engine.fetcher import AsyncWebFetcher
from src.ai.healer import AISelfHealer
from src.models.schemas import ExtractionRequest, ExtractionResult

logger = structlog.get_logger(__name__)


class IngestionPipeline:
    """End-to-end extraction orchestrator with autonomous fallback."""

    def __init__(self):
        self.fetcher = AsyncWebFetcher()
        self.healer = AISelfHealer()

    async def run(self, request: ExtractionRequest) -> ExtractionResult:
        start_time = time.perf_counter()
        raw_html = await self.fetcher.fetch_html(str(request.url))
        
        # Clean HTML - remove scripts and styles
        soup = BeautifulSoup(raw_html, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        
        cleaned_html = str(soup.body) if soup.body else raw_html[:10000]

        # AI Self-Healing Extraction
        data = await self.healer.extract_structured_data(
            html_snippet=cleaned_html, 
            schema=request.target_schema
        )

        elapsed_ms = (time.perf_counter() - start_time) * 1000

        return ExtractionResult(
            url=str(request.url),
            status="SUCCESS",
            data=data,
            healed_by_ai=True,
            execution_time_ms=round(elapsed_ms, 2)
        )
import pytest
from unittest.mock import AsyncMock, patch
from src.models.schemas import ExtractionRequest
from src.engine.pipeline import IngestionPipeline


@pytest.mark.asyncio
async def test_pipeline_execution():
    pipeline = IngestionPipeline()

    mock_html = "<html><body><h1>Example Domain</h1><p>Price: $99</p></body></html>"
    mock_extracted_data = {"title": "Example Domain", "price": "$99"}

    with patch.object(pipeline.fetcher, "fetch_html", new_callable=AsyncMock) as mock_fetch, \
         patch.object(pipeline.healer, "extract_structured_data", new_callable=AsyncMock) as mock_heal:
        
        mock_fetch.return_value = mock_html
        mock_heal.return_value = mock_extracted_data

        request = ExtractionRequest(
            url="https://example.com",
            target_schema={"title": "Page Title", "price": "Product Price"}
        )

        result = await pipeline.run(request)

        assert result.status == "SUCCESS"
        assert result.data["title"] == "Example Domain"
        assert result.data["price"] == "$99"
        assert result.healed_by_ai is True
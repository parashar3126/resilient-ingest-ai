import json
from typing import Dict, Any
from google import genai
from google.genai import types
import structlog
from src.core.config import settings

logger = structlog.get_logger(__name__)


class AISelfHealer:
    """LLM-based autonomous fallback when deterministic selectors fail."""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or settings.GEMINI_API_KEY
        self.client = genai.Client(api_key=self.api_key) if self.api_key else None

    async def extract_structured_data(self, html_snippet: str, schema: Dict[str, str]) -> Dict[str, Any]:
        """Extracts structured JSON matching target schema from unstructured DOM."""
        if not self.client:
            logger.warning("gemini_client_not_configured_mocking_response")
            return {k: f"Sample_{k}_value" for k in schema.keys()}

        prompt = f"""
        You are an autonomous data extraction engine.
        Extract structured information from the provided HTML snippet.
        
        Strictly adhere to this target schema:
        {json.dumps(schema, indent=2)}

        HTML Snippet:
        {html_snippet[:8000]}
        """

        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                ),
            )
            return json.loads(response.text)
        except Exception as exc:
            logger.error("ai_healing_failed", error=str(exc))
            raise exc
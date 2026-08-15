from pydantic import BaseModel, Field, HttpUrl
from typing import Dict, Any
from datetime import datetime, timezone


class ExtractionRequest(BaseModel):
    url: HttpUrl
    target_schema: Dict[str, str] = Field(
        ..., 
        description="Key-description map of fields to extract"
    )
    enable_ai_fallback: bool = True


class ExtractionResult(BaseModel):
    url: str
    status: str
    data: Dict[str, Any]
    healed_by_ai: bool = False
    execution_time_ms: float
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

from fastapi import FastAPI, HTTPException, status
from src.core.config import settings
from src.models.schemas import ExtractionRequest, ExtractionResult
from src.engine.pipeline import IngestionPipeline
from src.core.exceptions import IngestionBaseException

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Autonomous Web Ingestion and Schema Normalization Engine"
)

pipeline = IngestionPipeline()


@app.get("/health", tags=["System"])
async def health_check():
    return {"status": "healthy", "version": settings.VERSION}


@app.post("/api/v1/extract", response_model=ExtractionResult, tags=["Ingestion"])
async def extract_data(request: ExtractionRequest):
    try:
        result = await pipeline.run(request)
        return result
    except IngestionBaseException as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail={"error": exc.message, "context": exc.context}
        )
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Pipeline failure: {str(exc)}"
        )
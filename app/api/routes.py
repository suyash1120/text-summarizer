from fastapi import APIRouter, HTTPException
from app.schemas.summary_schema import(
    SummaryResponse,
    SummaryRequest
)
from app.services.summarization_service import( SummarizationService)

router = APIRouter()
summarizer = SummarizationService()
@router.post("/summarize",response_model=SummaryResponse)
def summarizer_text(request: SummaryRequest):
    try:
        summary = summarizer.summarize(
            request.text
        )
        return SummaryResponse(
            summary= summary,
            status="success"
        )
    except Exception:
        raise HTTPException(
            status_code = 502,
            detail="Summarization Service Failed !!"
        )
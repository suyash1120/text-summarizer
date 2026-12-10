from fastapi import APIRouter, HTTPException

from app.schemas.summary_schema import (
    SummaryRequest,
    SummaryResponse
)

from app.services.summarization_service import (
    SummarizationService
)


router = APIRouter()

summarizer = SummarizationService()


@router.post(
    "/summarize",
    response_model=SummaryResponse
)
def summarize_text(request: SummaryRequest):

    try:

        result = summarizer.summarize(
            text=request.text,
            style=request.style
        )

        return result

    except ValueError:
        raise HTTPException(
            status_code=502,
            detail="Invalid response received from AI model"
        )

    except RuntimeError:
        raise HTTPException(
            status_code=502,
            detail="AI summarization service unavailable"
        )
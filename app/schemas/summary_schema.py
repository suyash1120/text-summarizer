from pydantic import BaseModel, Field

class SummaryRequest(BaseModel):

    text:str = Field(
        min_length=50,
        description="Text that needs to be summarized"
    )

class SummaryResponse(BaseModel):
    summary:str
    status: str
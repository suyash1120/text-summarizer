from typing import Literal

from pydantic import BaseModel, Field


class SummaryRequest(BaseModel):

    text: str = Field(
        min_length=50,
        description="Text to summarize"
    )

    style: Literal[
        "concise",
        "bullet",
        "detailed",
        "executive"
    ] = "concise"


class UsageMetadata(BaseModel):

    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class SummaryResponse(BaseModel):

    title: str
    summary: str
    key_points: list[str]

    style: str
    status: str

    usage: UsageMetadata

class SummaryContent(BaseModel):

    title: str
    summary: str
    key_points: list[str]
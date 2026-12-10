import json

from pydantic import ValidationError

from app.infrastructure.groq_client import GroqClient
from app.prompts.summarization_prompt import SummarizationPrompt
from app.schemas.summary_schema import (
    SummaryContent,
    SummaryResponse,
    UsageMetadata
)


class SummarizationService:

    def __init__(self):

        self.llm = GroqClient()

    def summarize(self, text: str, style: str):

        messages = SummarizationPrompt.build_messages(
            text=text,
            style=style
        )

        result = self.llm.generate_response(messages)

        try:

            parsed_output = json.loads(result["content"])

            content = SummaryContent.model_validate(
                parsed_output
            )

        except (json.JSONDecodeError, ValidationError) as exc:

            raise ValueError(
                "LLM returned invalid summary output"
            ) from exc

        return SummaryResponse(
            title=content.title,
            summary=content.summary,
            key_points=content.key_points,
            style=style,
            status="success",
            usage=UsageMetadata(**result["usage"])
        )
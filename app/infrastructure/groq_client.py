from groq import (
    Groq,
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
    APIStatusError,
)

from app.core.config import settings


class GroqClient:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY,
            timeout=30.0,
            max_retries=2
        )

    def generate_response(self, messages: list):

        try:

            response = self.client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=messages,
                temperature=0.3,
                max_tokens=settings.MAX_OUTPUT_TOKENS,
                response_format={
                    "type": "json_object"
                }
            )

            return {
                "content": response.choices[0].message.content,
                "usage": {
                    "prompt_tokens": response.usage.prompt_tokens,
                    "completion_tokens": response.usage.completion_tokens,
                    "total_tokens": response.usage.total_tokens
                }
            }

        except AuthenticationError as exc:
            raise RuntimeError("Groq authentication failed") from exc

        except RateLimitError as exc:
            raise RuntimeError("Groq rate limit exceeded") from exc

        except APITimeoutError as exc:
            raise RuntimeError("Groq request timed out") from exc

        except APIConnectionError as exc:
            raise RuntimeError("Unable to connect to Groq") from exc

        except APIStatusError as exc:
            raise RuntimeError("Groq API returned an error") from exc
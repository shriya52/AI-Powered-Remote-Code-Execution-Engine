import os

from backend.ai.prompts import (
    ERROR_EXPLAINER_PROMPT
)


class AIProvider:

    def explain_error(
        self,
        code,
        language,
        error
    ):
        raise NotImplementedError


class OpenAIProvider(AIProvider):

    def explain_error(
        self,
        code,
        language,
        error
    ):

        prompt = ERROR_EXPLAINER_PROMPT.format(
            source_code=code,
            language=language,
            error_output=error
        )

        return {
            "available": False,
            "message": "AI provider not connected yet.",
            "prompt": prompt
        }


def get_ai_provider():

    provider = os.getenv(
        "AI_PROVIDER",
        "openai"
    )

    if provider == "openai":

        return OpenAIProvider()

    raise ValueError(
        "Unsupported AI provider."
    )
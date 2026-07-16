import os

from backend.ai.prompts import (
    ERROR_EXPLAINER_PROMPT
)
from backend.ai.prompts import CODE_REVIEW_PROMPT


class AIProvider:

    def explain_error(
        self,
        code,
        language,
        error
    ):
        raise NotImplementedError
    
    def review_code(
        self,
        code,
        language
    ):

        prompt = CODE_REVIEW_PROMPT.format(
            source_code=code,
            language=language
        )

        return {
            "available": False,
            "message": "AI provider not connected yet."
        }
    
    def analyze_complexity(
        self,
        code,
        language
    ):

        return {
            "available": False,
            "message": "AI provider not connected yet."
        }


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
            "message": "AI analysis unavailable.",
            "reason": "No AI provider configured."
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
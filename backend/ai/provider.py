import os

from backend.ai.prompts import (
    ERROR_EXPLAINER_PROMPT,
    CODE_REVIEW_PROMPT,
    COMPLEXITY_ANALYZER_PROMPT
)

from backend.ai.cache import (
    make_key,
    get_cached,
    set_cached
)


MAX_INPUT_CHARS = 5000
MAX_ERROR_CHARS = 3000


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
        raise NotImplementedError

    def analyze_complexity(
        self,
        code,
        language
    ):
        raise NotImplementedError


class OpenAIProvider(AIProvider):

    def explain_error(
        self,
        code,
        language,
        error
    ):

        code = code[:MAX_INPUT_CHARS]
        error = error[:MAX_ERROR_CHARS]

        key = make_key(
            code,
            language,
            error
        )

        cached = get_cached(key)

        if cached:
            return cached

        prompt = ERROR_EXPLAINER_PROMPT.format(
            source_code=code,
            language=language,
            error_output=error
        )

        result = {
            "available": False,
            "message": "AI analysis unavailable.",
            "reason": "No AI provider configured.",
            "prompt": prompt
        }

        set_cached(
            key,
            result
        )

        return result

    def review_code(
        self,
        code,
        language
    ):

        code = code[:MAX_INPUT_CHARS]

        key = make_key(
            code,
            language
        )

        cached = get_cached(key)

        if cached:
            return cached

        prompt = CODE_REVIEW_PROMPT.format(
            source_code=code,
            language=language
        )

        result = {
            "available": False,
            "message": "AI provider not connected yet.",
            "prompt": prompt
        }

        set_cached(
            key,
            result
        )

        return result

    def analyze_complexity(
        self,
        code,
        language
    ):

        code = code[:MAX_INPUT_CHARS]

        key = make_key(
            code,
            language
        )

        cached = get_cached(key)

        if cached:
            return cached

        prompt = COMPLEXITY_ANALYZER_PROMPT.format(
            source_code=code
        )

        result = {
            "available": False,
            "message": "AI provider not connected yet.",
            "prompt": prompt
        }

        set_cached(
            key,
            result
        )

        return result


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
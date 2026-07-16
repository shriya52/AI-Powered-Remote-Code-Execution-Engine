import os


class AIProvider:

    def analyze_code(
        self,
        code: str
    ):
        raise NotImplementedError


class OpenAIProvider(AIProvider):

    def analyze_code(
        self,
        code: str
    ):

        return {
            "message": "OpenAI integration coming soon."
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
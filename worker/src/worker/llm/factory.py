from llm.cache import CachedClient
from worker.config import Settings
from worker.llm.base import LlmClient
from worker.llm.gemini_client import GeminiClient
from worker.llm.mock import MockClient
from worker.llm.ollama_client import OllamaClient

def create_client(settings: Settings, provider: str | None = None, use_cache: bool = True) -> LlmClient:
    client = _build(settings, provider)
    if use_cache and client.name == "mock":
        return CachedClient(client)
    return client

def _build(settings: Settings, provider: str | None = None) -> LlmClient:
    provider = (provider or settings.llm_provider).lower()
    match provider:
        case "mock":
            return MockClient()
        case "ollama":
            _require(settings.ollama_model, "OLLAMA_MODEL")
            return OllamaClient(settings.ollama_model, settings.ollama_base_url)
        case "gemini":
            _require(settings.gemini_model, "GEMINI_MODEL")
            _require(settings.gemini_api_key, "GEMINI_API_KEY")
            return GeminiClient(settings.gemini_model, settings.gemini_api_key)
        case _:
            raise ValueError(f"{provider} is not supported.")



def _require(value: str, name: str) -> None:
    if not value:
        raise ValueError(f"{name} is required. Add it to your .env file.")
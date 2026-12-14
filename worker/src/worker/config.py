import os
from dataclasses import dataclass
from dotenv import load_dotenv, find_dotenv

@dataclass(frozen=True)
class Settings:
    llm_provider: str
    gemini_api_key: str
    gemini_model: str
    ollama_model: str
    ollama_base_url: str

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv(find_dotenv())
        return cls(
            llm_provider=os.getenv("LLM_PROVIDER"),
            gemini_api_key=os.getenv("GEMINI_API_KEY"),
            gemini_model=os.getenv("GEMINI_MODEL"),
            ollama_model=os.getenv("OLLAMA_MODEL"),
            ollama_base_url=os.getenv("OLLAMA_BASE_URL"),
        )
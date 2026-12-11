from typing import Protocol

class LlmClient(Protocol):
    name: str
    def complete_json(self, prompt:str, schema: dict) -> dict:
        ...
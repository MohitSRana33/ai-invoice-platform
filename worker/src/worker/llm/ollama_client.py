import json
from ollama import Client

class OllamaClient:
    name = "ollama"

    def __init__(self, model: str, host: str = "http://localhost:11434"):
        self.model = model
        self._client = Client(host = host)

    def complete_json(self, promt: str, schema: dict) -> dict:
        response = self._client.chat(
            model = self.model,
            messages = [{"role": "user", "content": promt}],
            format = schema,
            think=False,
            keep_alive= "30m",
            options ={"temperature": 0, "num_ctx": 4096, "num_predict": 1024},
        )
        return json.loads(response.message.content)

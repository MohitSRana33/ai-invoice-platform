import json
from google import genai

class GeminiClient:
    name = "gemini"

    def __init__(self, model: str, api_key: str):
        self.model = model
        self._client = genai.Client(api_key=api_key)

    def complete_json(self, prompt: str, schema: dict) -> dict:
        response = self._client.models.generate_content(
            model = self.model,
            contents = prompt,
            config = {
                "temperature": 0,
                "response_mime_type": "application/json",
                "response_json_schema": schema,
                },
        )
        return json.loads(response.text)

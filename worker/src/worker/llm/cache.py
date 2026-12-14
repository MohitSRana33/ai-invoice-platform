import hashlib
import json
import os
from pathlib import Path

from worker.llm.base import LlmClient

CACHE_VERSION = "v1"

class CachedClient:
    def __init__(self, inner: LlmClient, cache_dir: Path = Path("./cache/llm")):
        self.inner = inner
        self.name = f"cached-{inner.name}"
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents = True, exist_ok = True)
        self.hits = 0
        self.misses = 0

    def complete_json(self, prompt: str, schema: dict) -> dict:
        path = self.cache_dir / f"{self._key(prompt, schema)}.json"
        cached = self._read(path)
        if cached is not None:
            self.hits += 1
            return cached
        self.misses += 1
        result = self.inner.complete_json(prompt, schema)
        self._write(path, result)
        return result

    def _key(self, prompt: str, schema: dict) -> str:
        payload = json.dumps({
            "version": CACHE_VERSION,
            "provider": self.inner.name,
            "model": getattr(self.inner, "model"),
            "prompt": prompt,
            "schema": schema,
        }, sort_keys=True)

        return hashlib.sha224(payload.encode()).hexdigest()

    @staticmethod
    def _read(path: Path) -> dict | None:
        try:
            return json.loads(path.read_text())
        except (FileNotFoundError, json.JSONDecodeError):
            return None

    @staticmethod
    def _write(path: Path, result: dict) -> None:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(result, indent=2, sort_keys=True))
        os.replace(tmp, path)
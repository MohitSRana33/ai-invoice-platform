import argparse
import sys
import time
from pathlib import Path

from worker.config import Settings
from worker.llm.factory import create_client
from worker.prompts import Prompts
from worker.schema import Invoice

SCHEMA = Invoice.model_json_schema(mode="serialization")

def run_one(provider: str, text: str, settings: Settings, use_cache: bool) -> None:
    start = time.perf_counter()
    try:
        client = create_client(provider=provider, settings=settings, use_cache=use_cache)
        data = client.complete_json(Prompts.extraction_prompt(text), SCHEMA)
        invoice = Invoice.model_validate(data)
    except Exception as err:
        print(f"[{provider}] FAILED: {type(err).__name__}: {err}")
        return None
    ms = (time.perf_counter() - start) * 1000
    source = "cache" if getattr(client, "hits", 0) else "model"
    print(f"[{provider}] OK in {ms:.0f} ms (from {source})")
    print(invoice.model_dump_json(indent=2))
    return invoice

def main() -> None:
    parser = argparse.ArgumentParser(description="Extract invoices with one or more models.")
    parser.add_argument("file", type=Path, help="Path to a invoice text file.")
    parser.add_argument("--provider", default= None, help="mock, ollama, gemini or all (default: LLM_PROVIDER in .evn)")
    parser.add_argument("--no-cache", action="store_true", help="Always call the model")
    args = parser.parse_args()

    settings = Settings.from_env()
    if args.provider == "all":
        providers = ["ollama", "gemini"]
    else:
        providers = [args.provider or settings.llm_provider]
    text = args.file.read_text()

    results = {p: run_one(p, text, settings, not args.no_cache) for p in providers}

    if None in results.values():
        sys.exit(0)
    if len(results) > 1:
        dumps = [r.model_dump() for r in results.values()]
        same = all(d==dumps[0] for d in dumps)
        print("All providers agree" if same else "WARNING: providers disagree, compare the JSON above")

if __name__ == "__main__":
    main()

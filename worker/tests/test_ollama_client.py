import os
import datetime
from decimal import Decimal
from pathlib import Path

import httpx
import pytest
from dotenv import load_dotenv, find_dotenv

from worker.llm.ollama_client import OllamaClient
from worker.prompts import Prompts
from worker.schema import Invoice

load_dotenv(find_dotenv(usecwd=True))
Host = os.getenv("OLLAMA_BASE_URL")
SAMPLE = Path(__file__).parent/"fixtures"/"sample_invoice.txt"

def ollama_running() -> bool:
    try:
        return httpx.get(f"{Host}/api/tags").status_code == 200
    except httpx.HTTPError:
        return False

@pytest.mark.skipif(not ollama_running(), reason="Ollama client is not running")
def test_ollama_extracts_invoice():
    client = OllamaClient(os.getenv("OLLAMA_MODEL"), Host)
    schema = Invoice.model_json_schema(mode="serialization")
    data = client.complete_json(Prompts.extraction_prompt(SAMPLE.read_text()), schema)
    invoice = Invoice.model_validate(data)
    assert invoice.invoice_number == "SE/2026/0457"
    assert invoice.invoice_date == datetime.date(2026, 11, 28)
    assert invoice.total == Decimal("2360.00")

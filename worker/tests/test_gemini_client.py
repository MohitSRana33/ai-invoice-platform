import os
import datetime
from decimal import Decimal
from pathlib import Path

import pytest

from worker.llm.gemini_client import GeminiClient
from worker.prompts import Prompts
from worker.schema import Invoice
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(usecwd=True))
API_KEY = os.getenv("GEMINI_API_KEY")
SAMPLE = Path(__file__).parent/"fixtures"/"sample_invoice.txt"


@pytest.mark.skipif(not API_KEY, reason="GEMINI API key is required")
def test_gemini_extracts_invoice():
    client = GeminiClient(os.getenv("GEMINI_MODEL"), API_KEY)
    schema = Invoice.model_json_schema(mode="serialization")
    data = client.complete_json(Prompts.extraction_prompt(SAMPLE.read_text()), schema)
    invoice = Invoice.model_validate(data)
    assert invoice.invoice_number == "SE/2026/0457"
    assert invoice.invoice_date == datetime.date(2026, 11, 28)
    assert invoice.total == Decimal("2360.00")
    assert invoice.buyer.gstin == "29AAGFM5678K1Z2"
    assert len(invoice.items) == 2
    assert invoice.tax.igst == Decimal("360.00")
    assert invoice.tax.cgst == Decimal("0")


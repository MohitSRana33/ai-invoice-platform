import copy

DEFAULT_RESPONSE = {
    "doc_type": "invoice",
    "invoice_number": "INV-001",
    "invoice_date": "2026-12-01",
    "currency": "INR",
    "seller": {"name": "Acme Traders", "address": "Pune",
               "gstin": "27AAACA1234A1Z5", "state_code": "27"},
    "buyer": {"name": "Mehta Retail LLP", "address": "Pune",
              "gstin": "27AAGFM5678K1Z2", "state_code": "27"},
    "items": [{"description": "USB-C Cable", "hsn_code": "8544",
               "quantity": "4", "unit_price": "250.00", "amount": "1000.00"}],
    "subtotal": "1000.00",
    "tax": {"cgst": "90.00", "sgst": "90.00", "igst": "0"},
    "total": "1180.00",
}


class MockClient:
    """Fixed answer: no network, no cost, same result every time."""
    name = "mock"

    def __init__(self, response: dict | None = None):
        self.response = response or DEFAULT_RESPONSE
        self.calls = 0

    def complete_json(self, prompt: str, schema: dict) -> dict:
        self.calls += 1
        return copy.deepcopy(self.response)
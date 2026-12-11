class MockClient:
    name = "mock"

    def __init__(self, response: dict | None = None):
        self.response = response or {
            "vendor_name": "Acme Traders",
            "invoice_number": "INV-001",
            "invoice_date": "2026-01-10",
            "currency": "INR",
            "total": "1180.00",
        }
        self.call = 0

    def complete_json(self, prompt: str, response: dict) -> dict:
        self.call += 1
        return dict(self.response)
from decimal import Decimal
from worker.llm.mock import MockClient
from worker.schema import Invoice

def test_mock_return_valid_invoice():
    client = MockClient()
    schema = Invoice.model_json_schema(mode="serialization")
    invoice = Invoice.model_validate(client.complete_json("any promt", schema))
    assert  invoice.total == Decimal("1180.00")
    assert client.call == 1
    assert invoice.tax.cgst == invoice.tax.sgst

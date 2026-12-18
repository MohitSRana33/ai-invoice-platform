from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field
from enum import Enum

class DocType(str, Enum):
    INVOICE = "invoice"
    CREDIT_NOTE = "credit_note"


class Party(BaseModel):
    name: str
    address: str
    gstin: str | None = Field(default=None, description="15-character GSTIN, if printed")
    state_code: str | None = Field(default=None, description="2-digit GST state code, e.g. 27")


class LineItem(BaseModel):
    description: str
    hsn_code: str | None = Field(default=None, description="HSN/SAC code, if printed")
    quantity: Decimal
    unit_price: Decimal
    amount: Decimal = Field(description="quantity x unit_price, before tax")


class TaxBreakdown(BaseModel):
    cgst: Decimal = Decimal("0")
    sgst: Decimal = Decimal("0")
    igst: Decimal = Decimal("0")


class Invoice(BaseModel):
    doc_type: DocType = DocType.INVOICE
    invoice_number: str
    invoice_date: date
    currency: str = Field(description="ISO code, e.g. INR or EUR")
    seller: Party
    buyer: Party
    items: list[LineItem]
    subtotal: Decimal | None = Field(
        default=None, description="Sum of line amounts before tax. Leave empty if not printed.")
    tax: TaxBreakdown
    total: Decimal = Field(description="Grand total including tax")

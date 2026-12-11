from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field


class Invoice(BaseModel):
    vendor_name: str = Field(description="Company that issued the invoice")
    invoice_number: str = Field(description="Invoice number")
    invoice_date: date = Field(description="Date of invoice")
    currency: str = Field(description="Currency of invoice (ISO Code)")
    total: Decimal = Field(description="Grand total including tax")
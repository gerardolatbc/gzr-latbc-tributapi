from decimal import Decimal

from pydantic import BaseModel


class ISRResponse(BaseModel):
    income: Decimal
    deductions: Decimal
    taxable_base: Decimal
    rate: Decimal
    tax: Decimal

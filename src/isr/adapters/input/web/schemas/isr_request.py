from decimal import Decimal

from pydantic import BaseModel, Field


class ISRRequest(BaseModel):
    income: Decimal = Field(gt=0)
    deductions: Decimal = Field(ge=0)
    rate: Decimal = Field(gt=0, le=100)

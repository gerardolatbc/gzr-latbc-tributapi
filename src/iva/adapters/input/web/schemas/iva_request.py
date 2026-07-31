from decimal import Decimal

from pydantic import BaseModel


class IVARequest(BaseModel):
    subtotal: Decimal
    rate: Decimal

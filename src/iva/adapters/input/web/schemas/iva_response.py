from decimal import Decimal

from pydantic import BaseModel


class IVAResponse(BaseModel):
    subtotal: Decimal
    rate: Decimal
    iva: Decimal
    total: Decimal

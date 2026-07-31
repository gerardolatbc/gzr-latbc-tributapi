from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class IVA:
    subtotal: Decimal
    rate: Decimal
    iva: Decimal
    total: Decimal

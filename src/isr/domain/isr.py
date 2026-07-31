from dataclasses import dataclass
from decimal import Decimal


@dataclass
class ISR:
    income: Decimal
    deductions: Decimal
    taxable_base: Decimal
    rate: Decimal
    tax: Decimal

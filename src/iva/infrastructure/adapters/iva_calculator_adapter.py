from decimal import Decimal

from src.iva.application.ports.output.iva_calculator_port import IVACalculatorPort
from src.iva.domain.iva import IVA


class IVACalculatorAdapter(IVACalculatorPort):
    def calculate(self, subtotal: Decimal, rate: Decimal) -> IVA:
        iva = subtotal * rate / Decimal(100)
        total = subtotal + iva
        return IVA(subtotal=subtotal, rate=rate, iva=iva, total=total)

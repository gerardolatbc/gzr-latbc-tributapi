from decimal import Decimal

from src.iva.application.ports.input.calculate_iva_port import CalculateIVAPort
from src.iva.application.ports.output.iva_calculator_port import IVACalculatorPort
from src.iva.domain.iva import IVA


class CalculateIVAService(CalculateIVAPort):
    def __init__(self, iva_calculator: IVACalculatorPort):
        self.iva_calculator = iva_calculator

    def execute(self, subtotal: Decimal, rate: Decimal) -> IVA:
        return self.iva_calculator.calculate(subtotal, rate)

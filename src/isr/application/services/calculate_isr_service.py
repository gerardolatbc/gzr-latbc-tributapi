from decimal import Decimal

from src.isr.application.ports.input.calculate_isr_port import CalculateISRPort
from src.isr.application.ports.output.isr_calculator_port import ISRCalculatorPort
from src.isr.domain.isr import ISR


class CalculateISRService(CalculateISRPort):
    def __init__(self, calculator: ISRCalculatorPort):
        self.calculator = calculator

    def execute(self, income: Decimal, deductions: Decimal, rate: Decimal) -> ISR:
        return self.calculator.calculate(income, deductions, rate)

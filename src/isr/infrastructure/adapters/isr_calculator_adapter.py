from decimal import Decimal

from src.isr.application.ports.output.isr_calculator_port import ISRCalculatorPort
from src.isr.domain.isr import ISR


class ISRCalculatorAdapter(ISRCalculatorPort):
    def calculate(self, income: Decimal, deductions: Decimal, rate: Decimal) -> ISR:

        taxable_base = income - deductions

        if taxable_base < 0:
            taxable_base = Decimal(0)

        tax = taxable_base * rate / Decimal(100)

        return ISR(
            income=income,
            deductions=deductions,
            taxable_base=taxable_base,
            rate=rate,
            tax=tax,
        )

from abc import ABC, abstractmethod
from decimal import Decimal

from src.isr.domain.isr import ISR


class ISRCalculatorPort(ABC):
    @abstractmethod
    def calculate(self, income: Decimal, deductions: Decimal, rate: Decimal) -> ISR:
        pass

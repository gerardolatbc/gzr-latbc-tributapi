from abc import ABC, abstractmethod
from decimal import Decimal

from src.isr.domain.isr import ISR


class CalculateISRPort(ABC):
    @abstractmethod
    def execute(self, income: Decimal, deductions: Decimal, rate: Decimal) -> ISR:
        pass

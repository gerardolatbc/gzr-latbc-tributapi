from abc import ABC, abstractmethod
from decimal import Decimal


class IVACalculatorPort(ABC):
    @abstractmethod
    def calculate(self, subtotal: Decimal, rate: Decimal):
        pass

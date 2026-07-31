from abc import ABC, abstractmethod
from decimal import Decimal

from src.iva.domain.iva import IVA


class CalculateIVAPort(ABC):
    @abstractmethod
    def execute(self, subtotal: Decimal, rate: Decimal) -> IVA:
        pass

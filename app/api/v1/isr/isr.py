from fastapi import APIRouter, Depends
from src.isr.adapters.input.web.schemas.isr_request import ISRRequest
from src.isr.adapters.input.web.schemas.isr_response import ISRResponse
from src.isr.application.services.calculate_isr_service import CalculateISRService
from src.isr.infrastructure.adapters.isr_calculator_adapter import ISRCalculatorAdapter

isr_router = APIRouter(prefix="/isr", tags=["ISR"])


def get_service():

    adapter = ISRCalculatorAdapter()

    return CalculateISRService(adapter)


@isr_router.post("/calculate", response_model=ISRResponse)
def calculate_isr(
    request: ISRRequest, service: CalculateISRService = Depends(get_service)
):

    result = service.execute(request.income, request.deductions, request.rate)

    return ISRResponse(
        income=result.income,
        deductions=result.deductions,
        taxable_base=result.taxable_base,
        rate=result.rate,
        tax=result.tax,
    )

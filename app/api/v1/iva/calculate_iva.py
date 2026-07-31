from fastapi import APIRouter, Depends
from src.iva.adapters.input.web.schemas.iva_request import IVARequest
from src.iva.adapters.input.web.schemas.iva_response import IVAResponse
from src.iva.application.services.calculate_iva_service import CalculateIVAService
from src.iva.infrastructure.adapters.iva_calculator_adapter import IVACalculatorAdapter

calculate_iva_router = APIRouter(prefix="/iva", tags=["IVA"])


def get_service():
    adapter = IVACalculatorAdapter()
    return CalculateIVAService(adapter)


@calculate_iva_router.post("/calculate", response_model=IVAResponse)
def calculate_iva(
    request: IVARequest, service: CalculateIVAService = Depends(get_service)
):
    result = service.execute(request.subtotal, request.rate)
    return IVAResponse(
        subtotal=result.subtotal, rate=result.rate, iva=result.iva, total=result.total
    )

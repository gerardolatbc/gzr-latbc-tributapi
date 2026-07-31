from app.api.v1.healthcheck.health import health_router
from app.api.v1.isr.isr import isr_router
from app.api.v1.iva.calculate_iva import calculate_iva_router
from fastapi import FastAPI

app = FastAPI(
    title="TributAPI",
    version="0.1.0",
    description=(
        "API para realizar cálculos de IVA, "
        "ISR, retenciones y operaciones contables "
        "básicas sin depender de servicios externos."
    ),
)

app.include_router(health_router)
app.include_router(calculate_iva_router)
app.include_router(isr_router)

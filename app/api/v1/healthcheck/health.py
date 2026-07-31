from fastapi import APIRouter

health_router = APIRouter()


@health_router.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}

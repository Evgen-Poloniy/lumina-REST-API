from fastapi import APIRouter

router = APIRouter()

# GET /health | Endpoint for health checking
@router.get('/health')
async def health() -> dict[str, str]:
    return {"status": "ok"}

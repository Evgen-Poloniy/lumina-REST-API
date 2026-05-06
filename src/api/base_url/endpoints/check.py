from fastapi import APIRouter

router = APIRouter()

# GET /check | Endpoint for checking API-KEY for external services, whose use this LLM service
@router.get('/check')
async def health() -> dict[str, str]:
    return {"status": "ok"}

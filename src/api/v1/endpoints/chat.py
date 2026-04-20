from schemas.request import LLMRequest
from services.service import Service
from dependencies.dependencies import get_service

from fastapi import APIRouter, Depends
from utils.response import data_response


router = APIRouter()


# POST /chat | Endpoint for making request to LLM
@router.post('/chat')
async def chat(req: LLMRequest, service: Service = Depends(get_service)):
    answer = await service.get_answer(req.question)

    return data_response(answer)

from fastapi import Request
from services.llm_service import LLMService
from services.llm_service import LLMService

def get_service(request: Request) -> LLMService:
    return request.app.state.service

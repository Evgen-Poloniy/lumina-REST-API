from fastapi import Request
from src.services.llm_service import LLMService
from src.llms.llm import LLM
from src.repositories.repository import ContextRepository
from src.services.llm_service import LLMService

def get_model(request: Request) -> LLM:
    return request.app.state.model

def get_repository(request: Request) -> ContextRepository:
    return request.app.state.repository

def get_service(request: Request) -> LLMService:
    return request.app.state.service

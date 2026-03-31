from fastapi import Request
from src.services.llm_service import LLMService
from src.adapters.llm_models.llm_model import LLMModel
from src.adapters.repositories.repository import ContextRepository
from src.services.llm_service import LLMService

def get_model(request: Request) -> LLMModel:
    return request.app.state.model

def get_repository(request: Request) -> ContextRepository:
    return request.app.state.repository

def get_service(request: Request) -> LLMService:
    return request.app.state.service

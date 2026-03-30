from fastapi import Depends, Request
from src.adapters.repositories.local_repository import LocalRepository
from src.services.service import Service
from src.adapters.llm_models.qa_model import QAModel
from src.adapters.repositories.local_repository import LocalRepository

def get_model(request: Request) -> QAModel:
    return request.app.state.model

def get_repository(request: Request) -> LocalRepository:
    return request.app.state.repository

def get_service(
    model: QAModel = Depends(get_model),
    repository: LocalRepository = Depends(get_repository),
) -> Service:
    return Service(model, repository)

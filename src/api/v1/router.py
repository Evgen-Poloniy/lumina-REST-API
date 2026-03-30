from fastapi import APIRouter
from src.api.v1.endpoints.chat import router

api_router = APIRouter()
api_router.include_router(router, prefix="/api/v1")

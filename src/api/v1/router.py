from fastapi import APIRouter
from src.api.v1.endpoints.chat import router

v1_router = APIRouter()
v1_router.include_router(router, prefix="/api/v1")

from fastapi import APIRouter
from src.api.base_url.endpoints.health import router as health
from src.api.base_url.endpoints.check import router as apikey

baseurl_router = APIRouter()
baseurl_router.include_router(health)
baseurl_router.include_router(apikey)

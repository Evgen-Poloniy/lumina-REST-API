import os
import sys
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from loguru import logger
from contextlib import asynccontextmanager

from src.errors.llm_error import LLMError
from src.logger.logger import setup_logger
from src.middleware.logger import LoggingMiddleware
from src.middleware.auth import APIKeyMiddleware
from src.middleware.handlers.http_error import http_error_handler
from src.middleware.handlers.llm_error import llm_error_handler
from src.middleware.handlers.validation_error import validation_error_handler
from src.adapters.llm_models.qa_model import QAModel
from src.adapters.repositories.local_repository import LocalRepository
from src.api.v1.router import api_router
from src.api.health import router
from src.core.config import Config
from src.core.constant import CONFIG_PATH

config_path = os.getenv(CONFIG_PATH)
if config_path is None:
    logger.error(f'Missing env var "{CONFIG_PATH}"')
    sys.exit(1)

try:
    config = Config.load(config_path)
except Exception as e:
    logger.error(f'Error when loading config: {e}')
    sys.exit(1)

setup_logger(config.logger_config)

@asynccontextmanager
async def app_lifespan(app: FastAPI):
    try:
        logger.info("Loading the LLM")
        model = QAModel(config.llm_config)
        logger.info("The LLM loaded successfully")
    except Exception as e:
        logger.error(f"Error when loading the LLM: {e}")
        sys.exit(1)

    repository = LocalRepository(config.llm_config.context)

    app.state.api_key = config.api_key
    app.state.model = model
    app.state.repository = repository

    logger.info("Starting the server")

    yield

    logger.info("Shutting down the server")

app = FastAPI(lifespan=app_lifespan)
app.include_router(api_router)
app.include_router(router)
app.add_middleware(APIKeyMiddleware, api_key=config.api_key)
app.add_middleware(LoggingMiddleware)
app.add_exception_handler(HTTPException, http_error_handler)
app.add_exception_handler(LLMError, llm_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)

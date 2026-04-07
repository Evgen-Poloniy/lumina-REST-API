import os
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from loguru import logger
from contextlib import asynccontextmanager

from src.errors.llm_error import LLMError
from src.errors.repository_error import RepositoryError
from src.errors.validation_error import ValidationError
from src.logger.logger import setup_logger
from src.middlewares.logger import LoggingMiddleware
from src.middlewares.auth import APIKeyMiddleware
from src.middlewares.handlers.http_error import http_error_handler
from src.middlewares.handlers.llm_error import llm_error_handler
from src.middlewares.handlers.validation_error import validation_error_handler
from src.llms.qa_model import QAModel
from src.repositories.local_repository import LocalRepository
from src.services.service import Service
from src.api.base_url.router import baseurl_router as baseurl
from src.api.v1.router import v1_router as v1
from src.core.config import Config
from src.core.constant import CONFIG_PATH

config_path = os.getenv(CONFIG_PATH)
if config_path is None:
    message = f'Missing env var "{CONFIG_PATH}"'
    logger.error(message)
    raise ValidationError(message)

try:
    config = Config.load(config_path)
except Exception as e:
    message = f'Error when loading config: {e}'
    logger.error(message)
    raise ValidationError(message)

setup_logger(config.logger_config)

@asynccontextmanager
async def app_lifespan(app: FastAPI):
    try:
        logger.info("Loading the LLM")
        model = QAModel(config.llm_config)
        logger.info("The LLM loaded successfully")
    except Exception as e:
        message = f'Error when loading the LLM: {e}'
        logger.error(message)
        raise LLMError(message)

    try:
        logger.info("Connection with the database")
        repository = LocalRepository(config.storage_config.context)
        logger.info("The database connection established successfully")
    except Exception as e:
        message = f'Error when establishing connection with the database: {e}'
        logger.error(message)
        raise RepositoryError(message)

    service = Service(model, repository)

    app.state.repository = repository
    app.state.model = model
    app.state.service = service

    app.state.api_key = config.api_key

    logger.info("Starting the server")

    yield

    logger.info("Shutting down the server")

app = FastAPI(lifespan=app_lifespan)
app.include_router(baseurl)
app.include_router(v1)
app.add_middleware(APIKeyMiddleware, api_key=config.api_key)
app.add_middleware(LoggingMiddleware)
app.add_exception_handler(HTTPException, http_error_handler)
app.add_exception_handler(LLMError, llm_error_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)

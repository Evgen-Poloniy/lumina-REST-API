import os
import uvicorn
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from loguru import logger
from contextlib import asynccontextmanager

from errors.llm_error import LLMError
from errors.repository_error import RepositoryError
from errors.validation_error import ValidationError
from logger.logger import setup_logger
from middlewares.logger import LoggingMiddleware
from middlewares.auth import APIKeyMiddleware
from middlewares.handlers.http_error import http_error_handler
from middlewares.handlers.llm_error import llm_error_handler
from middlewares.handlers.validation_error import validation_error_handler
from llms.qa_model import QAModel
from repositories.local_repository import LocalRepository
from services.service import Service
from api.base_url.router import baseurl_router as baseurl
from api.v1.router import v1_router as v1
from core.config import Config
from core.constant import CONFIG_PATH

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

    logger.info(f"Starting the server on {config.api_host}:{config.api_port}")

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

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=config.api_host,
        port=config.api_port,
        access_log=False,
        log_config=None,
        reload=config.server_config.reload,
        timeout_graceful_shutdown=config.server_config.timeout_graceful_shutdown,
        timeout_keep_alive=config.server_config.timeout_keep_alive,
        workers=config.server_config.workers
    )

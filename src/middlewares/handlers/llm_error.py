import time

from fastapi import Request, status
from fastapi.responses import JSONResponse
from loguru import logger

from src.errors.llm_error import LLMError
from src.utils.error import error_response

# LLM error handler
async def llm_error_handler(request: Request, exc: LLMError) -> JSONResponse:
    start_time = time.time()

    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    code = 'LLM_ERROR'

    logger.bind(
        status=status_code,
        method=request.method,
        path=request.url.path,
        ip=request.client.host if request.client is not None else "unknown",
        latency=(time.time() - start_time) * 1000,
        code=code,
        message=exc.message
    ).error("Server error")

    return error_response(
        status_code,
        code,
        exc.message
    )

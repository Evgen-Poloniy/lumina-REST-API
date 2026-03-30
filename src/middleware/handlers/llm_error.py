from fastapi import Request, status
from fastapi.responses import JSONResponse
from loguru import logger

from src.errors.llm_error import LLMError
from src.utils.error import error_response

# LLM error handler
async def llm_error_handler(request: Request, exc: LLMError) -> JSONResponse:
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    code = 'LLM_ERROR'

    logger.error({
        "status": status_code,
        "method": request.method,
        "path": request.url.path,
        "ip": request.client.host if request.client is not None else "unknown",
        "code": code,
        "message": exc.message
    })

    return error_response(
        status_code,
        code,
        exc.message
    )

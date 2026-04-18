import time

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException
from loguru import logger

from src.utils.error import error_response


# HTTP error handler
async def http_error_handler(request: Request, exc: HTTPException) -> JSONResponse:
    start_time = time.time()

    status_code = exc.status_code
    code = 'HTTP_ERROR'
    message = str(exc)

    if status_code == status.HTTP_404_NOT_FOUND:
        code = 'NOT_FOUND'
    elif status_code == status.HTTP_405_METHOD_NOT_ALLOWED:
        code = 'METHOD_NOT_ALLOWED'
    elif status_code == status.HTTP_500_INTERNAL_SERVER_ERROR:
        code = 'SERVER_ERROR'
    elif status_code == status.HTTP_501_NOT_IMPLEMENTED:
        code = 'NOT_IMPLEMENTED'
    elif status_code == status.HTTP_503_SERVICE_UNAVAILABLE:
        code = 'SERVICE_UNAVAILABLE'
    else:
        code = 'UNKNOWN_ERROR'

    if status_code >= 400:
        logger.bind(
            status=status_code,
            method=request.method,
            path=request.url.path,
            ip=request.client.host if request.client is not None else "unknown",
            latency=(time.time() - start_time) * 1000,
            code=code,
            message=message
        ).warning("Client error")
    elif status_code >= 500:
        logger.bind(
            status=status_code,
            method=request.method,
            path=request.url.path,
            ip=request.client.host if request.client is not None else "unknown",
            latency=(time.time() - start_time) * 1000,
            code=code,
            message=message
        ).error("Server error")

    return error_response(
        status_code,
        code,
        message
    )

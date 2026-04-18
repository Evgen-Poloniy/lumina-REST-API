import time

from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from loguru import logger

from src.utils.error import error_response


# Validation error handler
async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    start_time = time.time()

    status_code = status.HTTP_400_BAD_REQUEST
    code = 'VALIDATION_ERROR'

    errors = []
    for error in exc.errors():
        loc = ".".join(str(l) for l in error["loc"])
        msg = error["msg"]
        errors.append(f"{loc}: {msg}")

    message = "; ".join(errors)

    logger.bind(
        status=status_code,
        method=request.method,
        path=request.url.path,
        ip=request.client.host if request.client is not None else "unknown",
        latency=(time.time() - start_time) * 1000,
        code=code,
        message=message
    ).warning("Client error")

    return error_response(
        status_code,
        code,
        message
    )

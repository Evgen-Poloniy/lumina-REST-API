from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException
from loguru import logger

from src.utils.error import error_response


# HTTP error handler
async def http_error_handler(request: Request, exc: HTTPException) -> JSONResponse:
    status_code = exc.status_code
    code = 'HTTP_ERROR'
    message = str(exc)


    if status_code >= 400:
        code = "CLIENT_ERROR"
        message = f"client error: {message}"

        logger.warning({
            "status": status_code,
            "method": request.method,
            "path": request.url.path,
            "ip": request.client.host if request.client is not None else "unknown",
            "code": code,
            "message": message
        })

        return error_response(
            status_code,
            code,
            message
        )
    elif status_code >= 500:
        code = "SERVER_ERROR"
        message = f"Internal server error: {message}"

    logger.error({
        "status": status_code,
        "method": request.method,
        "path": request.url.path,
        "ip": request.client.host if request.client is not None else "unknown",
        "code": code,
        "message": message
    })

    return error_response(
        status_code,
        code,
        message
    )

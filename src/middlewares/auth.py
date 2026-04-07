import time

from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from fastapi import Request, status, FastAPI

from src.utils.error import error_response


class APIKeyMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: FastAPI, api_key: str):
        super().__init__(app)
        self.api_key = api_key

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        start_time = time.time()

        public_paths = [
            "/",
            "/health",
            "/docs",
            "/openapi.json",
        ]

        if any(
            request.url.path == path or request.url.path.startswith(path + "/")
            for path in public_paths
        ):
            return await call_next(request)

        auth_header = request.headers.get("Authorization")

        if not auth_header:
            status_code = status.HTTP_401_UNAUTHORIZED
            code = 'UNAUTHORIZED'
            message = 'Authorization header missing'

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

        parts = auth_header.split()

        if len(parts) != 2 or parts[0] != "API-KEY":
            status_code = status.HTTP_401_UNAUTHORIZED
            code = 'UNAUTHORIZED'
            message = 'Invalid Authorization format'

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
                status.HTTP_401_UNAUTHORIZED,
                code,
                message
            )

        token = parts[1]

        if token != self.api_key:
            status_code = status.HTTP_401_UNAUTHORIZED
            code = 'UNAUTHORIZED'
            message = 'Invalid API key'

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
                status.HTTP_401_UNAUTHORIZED,
                code,
                message
            )

        return await call_next(request)

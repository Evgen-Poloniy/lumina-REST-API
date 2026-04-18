from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.base import RequestResponseEndpoint
from fastapi import Request
from loguru import logger
import time


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        start_time = time.time()
        client_ip = request.client.host if request.client is not None else "unknown"

        response = await call_next(request)

        if response.status_code < 400:
            logger.bind(
                status=response.status_code,
                method=request.method,
                path=request.url.path,
                ip=client_ip,
                latency=(time.time() - start_time) * 1000
            ).info("Request completed")

        return response

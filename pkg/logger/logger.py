from loguru import logger
from fastapi import Request

# Print log of event for handler layer
def logEvent(req: Request, action: str, status_code: int):
    address = req.client.host
    method = req.method
    url = str(req.url)

    logger.info(f"""
        Request from address: {address} | Action: {action} | Method: {method} | URL: {url} | Status code: {status_code}
    """)

# Print log of error for handler layer
def logError(req: Request, action: str, status_code: int, error_message: str):
    logEvent(req, action, status_code)
    logger.error(error_message)

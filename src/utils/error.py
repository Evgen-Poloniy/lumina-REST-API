#  Class for sending error to client
from fastapi.responses import JSONResponse


# JSON response with error
def error_response(status_code: int, error_code: str, message: str) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "error": {
                "code": error_code,
                "message": message,
            }
        },
    )

#  Class for sending error to client
from fastapi.responses import JSONResponse


# JSON response with error
def data_response(answer: str) -> JSONResponse:
    return JSONResponse(
        status_code=200,
        content={
            "data": {
                "answer": answer,
            }
        },
    )

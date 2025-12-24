from fastapi.responses import JSONResponse

# Send response with error to client by using json format
def json_err_resp(status_code: int, message: str) -> JSONResponse:
    return JSONResponse(
        content={
        "status_code": status_code,
        "error": message
        },
        status_code=status_code,
        media_type="application/json"
    )

# Send response with data to client by using json format
def json_data_resp(content, status_code: int) -> JSONResponse:
    return JSONResponse(
        content=content,
        status_code=status_code,
        media_type="application/json"
    )

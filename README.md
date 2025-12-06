# API LLM
 
This project is using **FastAPI** with support for asynchronous processing.

## Required

Version:
- Python: 3.14.0

## Overview

The service provides an HTTP API that allows you to:  
- Check the API status  
- Send synchronous requests to the LLM  
- Send asynchronous requests for background processing  
- Get answer from database, if is used asynchronous requests for LLM (database in API Gateway and API LLM must be connected)

## API Endpoints

| Method | Endpoint                     | Description                                                 |
|--------|------------------------------|-------------------------------------------------------------|
| GET    | `/health`                    | Check the API status                                        |
| POST   | `/requests/make_request`              | Send a synchronous request to the LLM                       |
| POST   | `/async_requests/make_request`        | Send an asynchronous request for background processing      |
| GET    | `/async_requests/get_answer/{answer_uuid}`  | Retrieve the answer from the database using the `answer_uuid` parameter (after an asynchronous request) |

## Example Requests for API LLM

1) GET /health
```bash
curl -X GET http://localhost:8080/health
```

2) POST /requests/make_request
```bash
curl -X POST http://localhost:8080/requests/make_request \
  -H "Content-Type: application/json" \
  -d '{
    "question": "question",
  }'
```

3) POST /async_requests/make_request
```bash
curl -X POST http://localhost:8080/async_requests/make_async_request \
  -H "Content-Type: application/json" \
  -d '{
    "answer_uuid": "answer_uuid"
    "question": "question",
  }'
```

4) GET /async_requests/get_answer/{answer_uuid}
```bash
curl -X POST http://localhost:8080/async_requests/get_answer/"answer_uuid"
```

## Deploy API LLM

Use this command to see commands for deploying API Gateway:
```
make info
```

1) Install libs:
```
make install
```

> If you cannot install the libraries required for the project, a list of all libraries will be provided below.

2) Run API LLM:
```
make
```

or

```
make run
```

> Library list:
```
Package            Version
------------------ ----------
annotated-doc      0.0.2
annotated-types    0.7.0
anyio              4.11.0
certifi            2025.10.5
charset-normalizer 3.4.4
click              8.3.0
colorama           0.4.6
fastapi            0.120.0
filelock           3.20.0
fsspec             2025.9.0
h11                0.16.0
huggingface-hub    0.36.0
idna               3.11
Jinja2             3.1.6
loguru             0.7.3
MarkupSafe         3.0.3
mpmath             1.3.0
networkx           3.5
numpy              2.3.4
packaging          25.0
pip                25.3
pydantic           2.12.3
pydantic_core      2.41.4
pydantic-settings  2.12.0
python-dotenv      1.2.1
PyYAML             6.0.3
regex              2025.10.23
requests           2.32.5
safetensors        0.6.2
setuptools         80.9.0
sniffio            1.3.1
starlette          0.48.0
sympy              1.14.0
tokenizers         0.22.1
torch              2.9.0
tqdm               4.67.1
transformers       4.57.1
typing             3.7.4.3
typing_extensions  4.15.0
typing-inspection  0.4.2
urllib3            2.5.0
uvicorn            0.38.0
win32_setctime     1.2.0
```

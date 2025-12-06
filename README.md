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

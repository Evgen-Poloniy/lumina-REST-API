# Lumina REST API

This project is using **FastAPI** to communicate with the Lumina LLM

## Required

Version:
- Python: 3.14.0
- Libraries from file "requirements.txt"

## Overview

The service provides an HTTP API that allows you to:
- Check the API status
- Send synchronous requests to the LLM
- Send asynchronous requests for background processing
- Get answer from database, if is used asynchronous requests for LLM (database in API Gateway and Lumina REST API must be connected)

## API Endpoints

| Method | Endpoint                     | Description                                                 |
|--------|------------------------------|-------------------------------------------------------------|
| GET    | `/health`                    | Check the API status                                        |
| POST   | `/requests/make_request`              | Send a synchronous request to the LLM                       |
| POST   | `/async_requests/make_request`        | Send an asynchronous request for background processing      |
| GET    | `/async_requests/get_answer/{answer_uuid}`  | Retrieve the answer from the database using the `answer_uuid` parameter (after an asynchronous request) |

## Example Requests for Lumina REST API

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

## LLM configuration

1) Choose type of model (contextual or generative) at config/config.yaml file

2) Context storage type and path configuration is required when a contextual model is used

## Deploy Lumina REST API

### Deploy Lumina REST API without Docker container:

1) Install libs:
```bash
python -m pip install -r requirements.txt
```

or

```bash
make install
```

2) Set environment variable
- Rename .env.example into .env
- Set correct value of env
- Execute command:
```bash
source config/.env
```

> or input env manually

```bash
export LUMINA_REST_API_CONFIG_PATH="config/config.yaml" \
  export LUMINA_REST_API_HOST="localhost" \
  export LUMINA_REST_API_PORT="3505" \
```

3) Run Lumina REST API:
```bash
python3 main.py
```

or

```bash
make
```

or

```bash
make run
```

### Deploy Lumina REST API in Docker container:

1) Build image
```bash
docker build -t lumina-rest-api-image .
```

or

```bash
make build-image
```

2) Run container
```bash
docker run --name lumina-rest-api \
  -v "$PWD/config:/lumina-rest-api/config" \
  --env-file config/.env \
  -p 8080:8080 \
  lumina-rest-api-image
```

> On Windows use $(pwd -W) instead $PWD

or

```bash
make run-container
```

3) Start container
```bash
docker start lumina-rest-api
```

or

```bash
make start
```

4) Stop
```bash
docker stop lumina-rest-api
```

or

```bash
make stop
```

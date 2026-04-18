# Lumina REST API

This project is using **FastAPI** to communicate with the Lumina LLM

## Required

Version:
- Python: 3.14.0
- Libraries from file "requirements.txt"

## Overview

The service provides an HTTP API that allows you to:
- Check the API status
- Send requests to the LLM

## API Endpoints

| Method | Endpoint                     | Description                                                 |
|--------|------------------------------|-------------------------------------------------------------|
| GET    | `/health`                    | Check the API status                                        |
| POST   | `/api/v1/chat`               | Send a request to the LLM                                   |

## Example Requests for Lumina REST API

1) GET /health
```bash
curl -X GET http://localhost:8080/health
```

2) POST /chat
```bash
curl -X POST http://localhost:8080/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "question",
  }'
```

## LLM configuration

1) Choose type of model (contextual or generative) at config/config.yaml file

2) Context storage type or path configuration is required at config

## Deploy Lumina REST API

### Deploy Lumina REST API without Docker container:

1) Install libs and uvicorn:
```bash
pip install -r requirements.txt
```

then

```bash
pip install uvicorn
```

or

```bash
make install
```

2) Set environment variable
- Set correct value of env at terminal

```bash
export CONFIG_PATH="config/config.yaml" \
  export API_HOST="localhost" \
  export API_PORT="8080" \
```

3) Run Lumina REST API:
```bash
uvicorn src.main:app --no-access-log --host localhost --port 5600 --workers 2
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

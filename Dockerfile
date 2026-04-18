FROM python:3.14-slim

WORKDIR /lumina-rest-api

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src/

CMD ["uvicorn", "src.main:app", "--no-access-log", "--host", $API_HOST, "--port", $API_PORT, "--workers", $WORKERS]

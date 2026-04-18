FROM python:3.14-slim

WORKDIR /lumina-rest-api

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src/

CMD ["uvicorn", "src.main:app", "--no-access-log", "--host", "0.0.0.0", "--port", "5600", "--workers", "1"]

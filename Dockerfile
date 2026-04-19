FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

RUN apt-get update \
 && apt-get install -y curl \
 && rm -rf /var/lib/apt/lists/*

COPY src ./src/

CMD ["uvicorn", "src.main:app", "--no-access-log", "--host", "0.0.0.0", "--port", "5600", "--workers", "1"]

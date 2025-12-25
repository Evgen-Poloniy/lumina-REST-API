FROM python:3.14-slim

WORKDIR /lumina-rest-api

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY internal ./internal/
COPY pkg/ ./pkg/
COPY main.py ./

CMD ["python3", "main.py"]

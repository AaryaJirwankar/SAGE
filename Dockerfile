FROM python:3.13-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

COPY requirements-docker.txt .
RUN pip install --no-cache-dir -r requirements-docker.txt

COPY src/ ./src/
COPY data/ ./data/
COPY eval/ ./eval/

RUN mkdir -p /app/storage

CMD ["python", "-m", "src.cli"]
FROM python:3.11.7-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    WEB_HOST=0.0.0.0

WORKDIR /app

COPY pyproject.toml README.md ./
COPY server ./server

RUN pip install --no-cache-dir .

EXPOSE 8080

CMD ["python", "-m", "server"]

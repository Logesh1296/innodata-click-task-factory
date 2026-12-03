FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN apt-get update && \
    apt-get install -y --no-install-recommends git less && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /workspace/click

COPY . .

RUN test "$(git rev-parse HEAD)" = \
    "cf19179e8e2fd54c601378cec9e0d21bb12b6fb1" && \
    python -m pip install --no-cache-dir "pytest==8.4.1" && \
    python -m pip install --no-cache-dir --editable .

LABEL org.opencontainers.image.title="Click benchmark baseline"
LABEL org.opencontainers.image.version="8.5.1"
LABEL org.opencontainers.image.revision="cf19179e8e2fd54c601378cec9e0d21bb12b6fb1"

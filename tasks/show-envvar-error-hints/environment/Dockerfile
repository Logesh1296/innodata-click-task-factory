FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

RUN apt-get update && \
    apt-get install -y --no-install-recommends git less && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

COPY click /workspace/click

WORKDIR /workspace/click

RUN python -m pip install --no-cache-dir pytest==8.4.1 && \
    python -m pip install --no-cache-dir -e .

CMD ["/bin/bash"]

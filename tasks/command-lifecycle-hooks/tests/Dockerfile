FROM python:3.12-slim

RUN python -m pip install --no-cache-dir \
    click==8.5.1 \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

# Non-interactive pager compatibility for Click's upstream tests.
RUN ln -s "$(command -v cat)" /usr/local/bin/less

# Destination for Harbor's transferred Click source.
RUN mkdir -p /workspace/click/src

WORKDIR /app

COPY . /tests/

ENV PYTHONPATH=/workspace/click/src

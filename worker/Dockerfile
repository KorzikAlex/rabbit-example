FROM ghcr.io/astral-sh/uv:python3.12-alpine3.23 AS base

WORKDIR /app

ENV UV_CACHE_DIR=/root/.cache/uv
ENV UV_PYTHON_CACHE_DIR=/root/.cache/uv/python
ENV UV_TOOL_BIN_DIR=/usr/local/bin

RUN apk add --no-cache curl

# Это нужно для компиляции в байткод(.pyc), чтобы ускорить запуск приложения.
ENV UV_COMPILE_BYTECODE=1
# Это нужно, чтобы не создавать символические ссылки на зависимости, а копировать их в виртуальное окружение.
ENV UV_LINK_MODE=copy
# Это нужно, чтобы не устанавливать зависимости для разработки.
ENV UV_NO_DEV=1

FROM base AS deps

COPY uv.lock pyproject.toml .python-version ./

COPY worker/pyproject.toml worker/pyproject.toml
COPY common/pyproject.toml common/pyproject.toml

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project --package worker

FROM deps AS build

COPY ./worker ./worker
COPY ./common ./common

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --package worker

FROM python:3.12-alpine3.23 AS prod

WORKDIR /app

COPY --from=build /app .
ENV PATH="/app/.venv/bin:$PATH"

CMD ["worker"]

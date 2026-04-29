FROM ghcr.io/astral-sh/uv:python3.12-alpine3.23 AS base

WORKDIR /app

ENV UV_CACHE_DIR=/root/.cache/uv

FROM base AS deps

COPY pyproject.toml uv.lock ./

RUN --mount=type=cache,target=/root/.cache/uv \
  uv sync --frozen --no-dev

FROM deps AS build

COPY . .

RUN --mount=type=cache,target=/root/.cache/uv \
  uv build --format wheel

FROM build AS prod

CMD ["uv", "run", "backend"]

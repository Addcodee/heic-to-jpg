FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen

COPY main.py ./

RUN mkdir -p /app/input /app/output

CMD ["uv", "run", "main.py"]

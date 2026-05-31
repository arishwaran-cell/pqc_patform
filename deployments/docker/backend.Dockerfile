FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN addgroup --system pqc && adduser --system --ingroup pqc pqc

WORKDIR /app

COPY pyproject.toml README.md /app/
COPY agents /app/agents
COPY backend /app/backend
COPY cbom /app/cbom
COPY crypto /app/crypto
COPY events /app/events
COPY graph /app/graph
COPY mcp_servers /app/mcp_servers
COPY proxy /app/proxy

RUN pip install --upgrade pip && pip install .

USER pqc
EXPOSE 8080

CMD ["uvicorn", "backend.__main__:app", "--host", "0.0.0.0", "--port", "8080", "--proxy-headers"]


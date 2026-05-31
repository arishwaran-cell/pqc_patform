# Local Development Workflow

## Prerequisites

- Python 3.12+
- uv
- Node.js 22 LTS for frontend checks
- Docker Engine with Compose v2
- OpenSSL CLI
- kubectl and Helm for cluster workflows

## Bootstrap

```powershell
.\scripts\windows\bootstrap-local.ps1
uv sync --all-extras
```

Linux:

```bash
./scripts/linux/bootstrap-local.sh
uv sync --all-extras
```

## Run The Local Stack

```powershell
docker compose --env-file .env -f deployments\compose\docker-compose.yml up -d --build
```

Services:

- API: `http://localhost:8080/healthz`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000`
- MinIO console: `http://localhost:9001`
- Vault: `https://localhost:8200`

Vault uses TLS and starts sealed/uninitialized. Initialize and unseal it with a
local ceremony before enabling Transit or PKI engines.

## Quality Gates

```powershell
uv run ruff check .
uv run ruff format --check .
uv run mypy agents backend cbom crypto events graph mcp_servers proxy tests
uv run pytest
```

## Compose Shutdown

```powershell
docker compose --env-file .env -f deployments\compose\docker-compose.yml down
```

Use `-v` only when intentionally deleting local state.

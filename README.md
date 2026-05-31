# Enterprise PQC Crypto-Agility Platform

Production-grade monorepo foundation for a local-first, air-gap compatible
crypto-agility and post-quantum migration platform.

## Quick Start

1. Generate local secrets and mTLS material:

   ```powershell
   .\scripts\windows\bootstrap-local.ps1
   ```

2. Start the self-hosted infrastructure stack:

   ```powershell
   docker compose --env-file .env -f deployments\compose\docker-compose.yml up -d --build
   ```

3. Run Python checks:

   ```powershell
   uv sync --all-extras
   uv run ruff check .
   uv run mypy agents backend cbom crypto events graph mcp_servers proxy tests
   uv run pytest
   ```

## Repository Layout

- `backend/`: async FastAPI control-plane API.
- `agents/`: deterministic agent state, supervisor, and orchestration models.
- `mcp_servers/`: MCP execution boundary services.
- `graph/`: Neo4j graph schema and client boundary.
- `proxy/`: TLS/proxy policy models.
- `crypto/`: OpenSSL/OQS/PKCS#11/Vault provider boundary models.
- `cbom/`: cryptographic bill of materials models and APIs.
- `events/`: Kafka/Redis Streams event contracts and publishers.
- `policies/`: OPA/Rego policy bundles.
- `frontend/`: Next.js enterprise UI foundation.
- `deployments/`: Docker, Compose, Kubernetes, and Helm assets.
- `telemetry/`: OpenTelemetry, Prometheus, Grafana, and Loki configuration.
- `tests/`: unit and contract tests.
- `scripts/`: local and air-gap bootstrap automation.

Cloud services are intentionally not required.


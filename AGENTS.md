# Enterprise PQC Crypto-Agility Platform Rules

## Core Engineering Principles

- Production-grade implementations only
- Enterprise-ready architecture only
- Async-first design mandatory
- Strong typing required everywhere
- Deterministic execution required
- Modular architecture mandatory
- Local-first deployment mandatory
- Air-gapped deployment compatibility required
- Zero-trust security model required

---

# Mandatory Standards Compliance

All implementations MUST follow official standards and documentation.

Mandatory references:

- NIST FIPS 203
- NIST FIPS 204
- NIST FIPS 205
- NIST FIPS 206
- RFC 8446 TLS 1.3
- OpenSSL official provider semantics
- Open Quantum Safe documentation
- MCP specification
- LangGraph official semantics
- Neo4j official semantics
- Kubernetes official semantics
- OPA/Rego official semantics
- PKCS#11 specification

DO NOT:
- invent cryptographic semantics
- invent TLS behavior
- invent provider semantics
- invent MCP semantics
- invent orchestration semantics

---

# Python Standards

- Python 3.12+
- Pydantic v2 mandatory
- FastAPI async APIs only
- asyncio-first architecture
- No synchronous network calls
- No blocking I/O inside async contexts
- Strong typing mandatory
- MyPy compatibility required
- Ruff compliance required

Mandatory:
- dependency injection
- structured logging
- correlation IDs
- retry-safe workflows
- timeout handling
- cancellation support

---

# Security Requirements

Mandatory:
- mTLS everywhere
- RBAC enforcement
- signed service communication
- signed agent communication
- encrypted secrets only
- zero plaintext persistence
- secure memory sanitization
- certificate pinning
- immutable audit trails
- provider isolation

DO NOT:
- hardcode secrets
- hardcode credentials
- store plaintext keys
- expose private material in logs

---

# Cryptography Requirements

Use only:
- OpenSSL
- liboqs
- oqs-provider
- PKCS#11
- Vault
- SoftHSM

Mandatory:
- real cryptographic operations
- deterministic cryptographic workflows
- hybrid cryptography support
- runtime provider switching
- crypto-agility support
- PQC readiness

Supported algorithms:
- ML-KEM
- ML-DSA
- SLH-DSA
- FN-DSA

Future-ready:
- HQC
- BIKE
- Classic McEliece

DO NOT:
- implement fake encryption
- generate toy cryptography
- invent unsupported TLS extensions

---

# MCP Requirements

All MCP implementations MUST:
- follow official MCP specification
- use official Python MCP SDK
- support SSE transport
- support stdio transport
- support structured outputs
- support tracing
- support retries
- support health checks

MCP tools execute.
Agents reason.

---

# Multi-Agent Architecture Rules

Mandatory patterns:
- Hierarchical Supervisor Pattern
- Orchestrator-Worker Pattern
- Event-Driven Agent Pattern
- Graph-Enhanced Reasoning Pattern
- Human-in-the-loop Governance Pattern
- Deterministic Execution Boundary Pattern
- Checkpointed Workflow Pattern
- Distributed State Machine Pattern

Agents MUST:
- remain deterministic
- support rollback
- support checkpoint recovery
- support auditability

---

# Event-Driven Architecture Rules

Use:
- Kafka OR Redis Streams

Mandatory:
- idempotency
- retries
- dead-letter queues
- ordering guarantees
- replay support
- correlation IDs

---

# Observability Requirements

Mandatory:
- OpenTelemetry tracing
- Prometheus metrics
- Grafana dashboards
- Loki logging
- structured logging
- distributed trace propagation

All services MUST expose:
- health checks
- readiness probes
- liveness probes
- metrics endpoints

---

# Kubernetes Standards

Mandatory:
- namespace isolation
- RBAC
- network policies
- resource limits
- pod security policies
- rolling deployments
- Helm support

Support:
- ingress deployment
- sidecar deployment
- service mesh deployment

---

# GraphRAG Requirements

Use:
- Neo4j Community Edition

Mandatory:
- dependency graphs
- trust relationships
- blast radius analysis
- remediation planning
- attack surface mapping

---

# Testing Requirements

Mandatory:
- unit tests
- integration tests
- interoperability tests
- rollback tests
- chaos tests
- security tests

All critical workflows MUST:
- support deterministic replay
- support rollback recovery
- support observability instrumentation

---

# Repository Standards

Mandatory structure:

backend/
agents/
mcp_servers/
graph/
proxy/
crypto/
cbom/
events/
policies/
frontend/
deployments/
telemetry/
tests/
docs/
scripts/

---

# Coding Rules

DO:
- generate production-grade code
- generate deployable code
- generate modular code
- generate reusable abstractions
- generate typed APIs
- generate OpenAPI specs
- generate async-safe workflows

DO NOT:
- generate placeholder implementations
- generate toy examples
- generate pseudo-code
- generate incomplete stubs
- generate fake integrations
- generate hallucinated SDK APIs

---

# Operational Requirements

Mandatory:
- local-first deployment
- offline capability
- air-gap compatibility
- self-hosted infrastructure
- deterministic deployment workflows

Cloud providers must NOT be required.

---

# Deployment Standards

Support:
- Docker
- Docker Compose
- Kubernetes
- Helm

Mandatory:
- rolling upgrades
- rollback support
- disaster recovery
- backup/restore workflows
- HA deployment readiness

---

# Frontend Standards

Use:
- Next.js
- TypeScript
- Tailwind
- shadcn/ui

Mandatory:
- enterprise UX
- RBAC-aware UI
- audit visibility
- telemetry visualization
- graph visualization

---

# Final Rules

Every generated component MUST:
- compile
- deploy
- integrate cleanly
- expose observability
- support rollback
- support tracing
- follow standards compliance
- remain cryptographically realistic

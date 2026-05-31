# Enterprise Crypto-Agility and Post-Quantum Migration Platform

## Executive Summary

This architecture defines a production-grade platform for discovering,
governing, migrating, validating, and rolling back cryptographic usage across an
enterprise estate. It is designed for local-first and air-gapped operation, with
no dependency on managed cloud services.

The platform is split into five planes:

- Control plane: FastAPI APIs, workflow engine, governance, RBAC, policy, and
  orchestration.
- Execution plane: deterministic workers and MCP tools that execute bounded
  tasks under policy.
- Crypto plane: OpenSSL provider broker, oqs-provider, liboqs, PKCS#11,
  Vault, SoftHSM, certificate services, and TLS policy enforcement.
- Knowledge plane: PostgreSQL, Neo4j Community Edition, MinIO, CBOM evidence,
  and GraphRAG retrieval.
- Operations plane: Kafka, Redis, OpenTelemetry, Prometheus, Grafana, Loki,
  Helm, Docker, Kubernetes, backups, and disaster recovery.

Agents reason. MCP tools execute. Deterministic state machines own platform
truth. Human approval is mandatory for production-impacting crypto changes.

## Standards And Compliance Baseline

| Area | Required source | Architecture rule |
| --- | --- | --- |
| ML-KEM | NIST FIPS 203 | Use provider-backed ML-KEM only. No in-process custom KEM implementation. |
| ML-DSA | NIST FIPS 204 | Use provider-backed ML-DSA only. Signature profiles are policy versioned. |
| SLH-DSA | NIST FIPS 205 | Use provider-backed SLH-DSA for high-assurance signing profiles where latency and size are acceptable. |
| FN-DSA | NIST FIPS 206 | Standards-gated. No invented semantics. Production enablement waits for final official standard and provider support. |
| TLS | RFC 8446 | No custom TLS extensions. TLS 1.3 negotiation uses supported groups, signature algorithms, certificates, and key schedule semantics from compliant TLS stacks. |
| Providers | OpenSSL provider docs | Algorithms are fetched through OpenSSL provider interfaces and property queries. Provider configuration is explicit and auditable. |
| OQS | Open Quantum Safe docs | oqs-provider and liboqs are used for OQS-supported algorithms and hybrid interoperability testing. |
| MCP | MCP specification | MCP servers expose typed tools over stdio and remote transports, with compatibility transport handling by protocol version. |
| LangGraph | LangGraph semantics | Workflows are state graphs with checkpointing, interrupts, replay, and typed state. |
| Neo4j | Neo4j semantics | Graph writes are transactional Cypher operations with constraints and indexes. |
| OPA/Rego | OPA docs | Governance decisions are Rego policies over signed input bundles. |
| PKCS#11 | OASIS PKCS#11 | Token-backed operations use Cryptoki mechanisms and never expose private key material. |
| Kubernetes | Kubernetes architecture | Deployments follow control plane and node semantics, RBAC, namespaces, network policies, probes, and resource controls. |

## High-Level Architecture

```mermaid
flowchart TB
  subgraph Users["Users and Governance"]
    UI["Next.js RBAC UI"]
    SecOps["Security Operators"]
    Approvers["HITL Approvers"]
  end

  subgraph Control["Control Plane"]
    API["FastAPI API Gateway"]
    Authz["Identity, RBAC, OPA"]
    Workflow["LangGraph Workflow Engine"]
    Supervisor["Agent Supervisor"]
    Governance["Governance Service"]
    Rollout["Rollout Controller"]
  end

  subgraph Exec["Execution Plane"]
    MCPGW["MCP Gateway"]
    MCPTools["MCP Tool Servers"]
    Workers["Async Workers"]
    Scanners["Discovery Scanners"]
  end

  subgraph Crypto["Crypto Plane"]
    Broker["Crypto Provider Broker"]
    OpenSSL["OpenSSL 3 Provider Contexts"]
    OQS["oqs-provider and liboqs"]
    PKCS11["PKCS#11 Tokens and SoftHSM"]
    Vault["Vault PKI and Transit"]
    TLSProxy["Hybrid TLS Proxy"]
  end

  subgraph Knowledge["Knowledge Plane"]
    PG["PostgreSQL"]
    Neo4j["Neo4j Community"]
    MinIO["MinIO WORM Evidence"]
    CBOM["CBOM Repository"]
  end

  subgraph Events["Event Plane"]
    Kafka["Kafka Event Log"]
    Redis["Redis Cache, Locks, Rate Limits"]
    DLQ["Retry and DLQ Topics"]
  end

  subgraph Ops["Observability and Delivery"]
    OTel["OpenTelemetry Collector"]
    Prom["Prometheus"]
    Grafana["Grafana"]
    Loki["Loki"]
    Helm["Helm and GitOps Bundles"]
  end

  UI --> API
  SecOps --> UI
  Approvers --> Governance
  API --> Authz
  API --> Workflow
  Workflow --> Supervisor
  Supervisor --> MCPGW
  MCPGW --> MCPTools
  MCPTools --> Workers
  Workers --> Scanners
  Workers --> Broker
  Broker --> OpenSSL
  OpenSSL --> OQS
  Broker --> PKCS11
  Broker --> Vault
  TLSProxy --> Broker
  Workflow <--> PG
  Scanners --> CBOM
  CBOM --> Neo4j
  Workflow --> Kafka
  Workers --> Kafka
  Kafka --> DLQ
  API --> Redis
  OTel --> Prom
  OTel --> Loki
  Prom --> Grafana
  Rollout --> Helm
  Governance --> MinIO
  Neo4j --> Workflow
```

## Trust Boundaries

| Boundary | Crossed by | Controls |
| --- | --- | --- |
| Human to platform | Browser, CLI, API tokens | mTLS, OIDC or local identity provider, RBAC, MFA, audit logging, session binding |
| API to workflow | REST/gRPC events | Pydantic v2 validation, correlation IDs, authorization decisions, replay-safe commands |
| Agent to MCP | Tool calls | MCP gateway allowlists, typed schemas, policy evaluation, signed request envelopes |
| MCP to infrastructure | Kubernetes, Vault, OpenSSL, Neo4j, scanners | Per-tool service accounts, network policies, command allowlists, timeouts, evidence capture |
| Workflow to event log | Kafka writes | Idempotency keys, schema validation, transactional producer settings, signed event metadata |
| Crypto broker to providers | OpenSSL, PKCS#11, Vault | Provider allowlist, capability registry, property queries, pinning, no plaintext private key export |
| Data stores | PostgreSQL, Neo4j, MinIO | mTLS, encryption at rest, least privilege, backups, integrity checks |
| Air-gap import | OCI images, charts, wheels, models, policies | Offline signatures, SBOM/CBOM validation, malware scan, reproducible manifest, quarantine |

## Security Zones

| Zone | Contents | Network posture |
| --- | --- | --- |
| Z0 Root trust | Offline root CA, recovery keys, signing keys | Offline except controlled ceremony |
| Z1 Access | UI, ingress, API gateway | North-south mTLS, WAF-compatible ingress, RBAC |
| Z2 Control | workflow engine, supervisor, governance, OPA | East-west mTLS, strict service accounts |
| Z3 Execution | MCP tools, scanners, workers, rollout jobs | Isolated namespaces, egress allowlists, sandboxed pods |
| Z4 Crypto | provider broker, HSM, SoftHSM, Vault, CA | Most restricted; no direct user access; certificate pinning |
| Z5 Data | PostgreSQL, Neo4j, MinIO, Kafka | Private network only, backup jobs, immutable audit paths |
| Z6 Observability | OTel, Prometheus, Grafana, Loki | Redacted telemetry, read-mostly access |
| Z7 Air-gap staging | image registry, package mirror, policy bundles | No outbound internet; signed import gate |

```mermaid
flowchart LR
  Z0["Z0 Offline Root Trust"] --> Z4["Z4 Crypto Zone"]
  Z1["Z1 Access Zone"] --> Z2["Z2 Control Zone"]
  Z2 --> Z3["Z3 Execution Zone"]
  Z3 --> Z5["Z5 Data Zone"]
  Z3 --> Z4
  Z2 --> Z6["Z6 Observability Zone"]
  Z7["Z7 Air-gap Staging"] --> Z2
  Z7 --> Z3
```

## Threat Model

### Assets

- Private keys, HSM tokens, Vault recovery material, CA certificates.
- TLS policy profiles, provider configurations, algorithm capability registry.
- CBOM, SBOM, asset inventory, graph topology, trust relationships.
- Migration plans, approvals, rollback manifests, audit evidence.
- Kubernetes service accounts, MCP tool credentials, database credentials.

### Primary Threats And Mitigations

| Threat | Scenario | Mitigation |
| --- | --- | --- |
| Harvest-now-decrypt-later | Adversary records TLS traffic before migration | Prioritize ML-KEM/hybrid-ready services by data lifetime and exposure; report negotiated groups; enforce policy deadlines |
| TLS downgrade | Endpoint silently negotiates weaker profile | Pin TLS 1.3 policy, capture handshake evidence, reject unauthorized fallback, alert on profile drift |
| Provider substitution | Malicious provider module replaces approved provider | Signed provider binaries, immutable image digests, provider hash registry, startup attestation |
| Algorithm confusion | Key or certificate used under wrong algorithm profile | Typed key metadata, provider capability IDs, OPA policy, CBOM lineage |
| Key exfiltration | Tool or agent extracts private material | PKCS#11 non-exportable keys, Vault transit, no secret logs, memory zeroization, crypto zone isolation |
| MCP tool abuse | Agent prompts trigger privileged operations | Agents cannot execute directly; MCP gateway enforces schemas, RBAC, OPA, allowlists, and approvals |
| Prompt injection | Asset metadata or documents manipulate planning agents | Treat retrieval as untrusted input, structured output validation, deterministic state machine guardrails |
| Event replay | Old approval or rollout command replayed | Event signatures, monotonic workflow versions, idempotency keys, nonce and correlation validation |
| Graph poisoning | False dependency or trust edge corrupts blast-radius analysis | Source attribution, confidence score, provenance, review gates for high-risk graph updates |
| Policy bypass | Rollout runs without approval | Admission policies, workflow state preconditions, signed approval artifacts |
| Audit tampering | Evidence is edited after the fact | Append-only audit tables, MinIO object lock, event hash chain, signed evidence bundles |
| Supply chain compromise | Imported image or wheel is modified | Offline registry, SBOM, CBOM, signature verification, pinned digests, quarantine |
| Kubernetes escape | Compromised worker accesses crypto zone | Pod security, seccomp, network policies, separate service accounts, no hostPath, resource limits |
| Observability leakage | Secrets appear in traces or logs | Redaction processors, secret scanners, structured logging rules, denylist attributes |

## Distributed Systems Topology

### Kubernetes Namespaces

| Namespace | Services | Controls |
| --- | --- | --- |
| `pqc-access` | frontend, ingress, API gateway | ingress policy, external mTLS, RBAC |
| `pqc-control` | workflow, supervisor, governance, OPA | network policies, read/write PostgreSQL |
| `pqc-execution` | workers, scanner jobs, rollout jobs | short-lived service accounts, job TTLs |
| `pqc-mcp` | MCP gateway and MCP tool servers | tool allowlists, no direct internet |
| `pqc-crypto` | provider broker, Vault, SoftHSM, CA, TLS proxy | crypto zone isolation, pinned peers |
| `pqc-data` | PostgreSQL, Neo4j, MinIO | private storage classes, backups |
| `pqc-events` | Kafka, schema registry, Redis | partition-level ordering, DLQ topics |
| `pqc-observability` | OTel, Prometheus, Grafana, Loki | redacted telemetry, read-only dashboards |
| `pqc-airgap` | registry mirror, package mirror, bundle validator | import-only workflow |

### Core Runtime Rules

- All services are async-first. FastAPI handlers are non-blocking and delegate
  blocking work to bounded workers or external services.
- Every command has a `correlation_id`, `tenant_id`, `workflow_id`,
  `idempotency_key`, `policy_profile_id`, and `actor`.
- State transitions are persisted before side effects when possible.
- External effects are modeled as commands with typed compensating actions.
- Readiness checks verify dependencies, provider capability, policy bundle hash,
  and event schema compatibility.

## Service Boundary Definitions

| Service | Owns | Does not own | Interfaces |
| --- | --- | --- | --- |
| API Gateway | request validation, auth context, OpenAPI | workflow decisions, crypto operations | HTTPS/mTLS REST |
| Identity/RBAC | roles, service identity mapping | policy logic | OIDC/local IdP, OPA data bundles |
| Governance Service | approval records, exceptions, risk acceptance | tool execution | REST, Kafka, MinIO evidence |
| Workflow Engine | deterministic state machines, checkpoints | raw infrastructure access | LangGraph, PostgreSQL, Kafka |
| Agent Supervisor | agent task allocation, structured reasoning outputs | privileged side effects | LangGraph nodes, MCP client |
| MCP Gateway | tool routing, schemas, policy checks, traces | business decisions | stdio, SSE compatibility, streamable HTTP where supported |
| Discovery Service | endpoint, code, cert, and protocol inventory | remediation | scanners, Kafka, CBOM writes |
| CBOM Service | cryptographic bill of materials | provider switching | CBOM API, MinIO, Neo4j |
| Graph Service | Neo4j schema, graph ingest, graph queries | source-of-truth approvals | Bolt/mTLS, Cypher templates |
| Crypto Provider Broker | provider lifecycle, capability registry, crypto API facade | custom algorithm implementation | gRPC/REST, OpenSSL, PKCS#11, Vault |
| TLS Policy Service | TLS profiles, handshake evidence, proxy config | TLS protocol invention | Envoy/nginx/OpenSSL configs, Kafka |
| Rollout Controller | deployment plans, canaries, rollback triggers | approval authority | Kubernetes API, Helm, Kafka |
| Audit Service | immutable events, evidence hash chain | editing historic records | PostgreSQL, Kafka, MinIO |
| Observability Service | traces, metrics, logs, alerts | business state | OTel, Prometheus, Loki |

## Agent Topology

```mermaid
flowchart TB
  Sup["Enterprise PQC Supervisor"]
  Mig["Migration Orchestrator"]
  Disc["Discovery Agent"]
  CBOMAgent["CBOM Agent"]
  GraphAgent["GraphRAG Agent"]
  PolicyAgent["Policy Agent"]
  CryptoAgent["Crypto Provider Agent"]
  TLSAgent["TLS Migration Agent"]
  RolloutAgent["Rollout Agent"]
  ValidateAgent["Validation Agent"]
  RollbackAgent["Rollback Agent"]
  ReportAgent["Evidence and Reporting Agent"]

  Sup --> Mig
  Mig --> Disc
  Mig --> CBOMAgent
  Mig --> GraphAgent
  Mig --> PolicyAgent
  Mig --> CryptoAgent
  Mig --> TLSAgent
  Mig --> RolloutAgent
  Mig --> ValidateAgent
  Mig --> RollbackAgent
  Mig --> ReportAgent
```

Agent rules:

- The supervisor assigns work and validates structured outputs.
- Orchestrators decompose objectives into deterministic commands.
- Workers execute only through MCP tools or internal typed services.
- LLM output is advisory until it passes schema validation, policy validation,
  and state-machine preconditions.
- Human-in-the-loop interrupts are required for production rollout, crypto
  provider changes, key generation, certificate issuance, exception approvals,
  and destructive rollback.

## MCP Topology

```mermaid
flowchart LR
  Agent["Agent Runtime"] --> Client["MCP Client"]
  Client --> GW["MCP Gateway"]
  GW --> Inv["inventory-mcp"]
  GW --> TLS["tls-scan-mcp"]
  GW --> OSSL["openssl-provider-mcp"]
  GW --> PKCS["pkcs11-mcp"]
  GW --> VaultMCP["vault-mcp"]
  GW --> Neo["neo4j-mcp"]
  GW --> OPA["opa-mcp"]
  GW --> K8s["kubernetes-mcp"]
  GW --> Evidence["evidence-mcp"]
```

MCP execution boundaries:

- Each MCP server has a single bounded capability family.
- Tool schemas are versioned and validated by Pydantic v2.
- Tool calls carry signed actor, workflow, policy, and correlation metadata.
- The gateway rejects calls that lack approval preconditions.
- Stdio is used for local, single-tenant tools.
- SSE compatibility is provided for protocol versions that require it.
- Streamable HTTP can be enabled for current MCP-compatible remote deployments
  when the official SDK and client versions are aligned.
- Tools return structured results, evidence references, and retry semantics.

## Event-Driven Architecture

Kafka is the primary event log. Redis is used for cache, rate limits, leases,
short-lived coordination, and local fallback. Redis Streams can be used for
single-node edge deployments, but the enterprise topology uses Kafka for
durability, partitioning, replay, and consumer-group isolation.

### Topic Model

| Topic | Key | Producer | Consumer |
| --- | --- | --- | --- |
| `asset.discovered.v1` | tenant/env/asset | discovery | CBOM, graph |
| `crypto.observed.v1` | tenant/env/asset | scanner, TLS proxy | graph, risk |
| `cbom.created.v1` | tenant/env/artifact | CBOM | graph, audit |
| `policy.evaluated.v1` | tenant/workflow | governance | workflow, audit |
| `migration.plan.proposed.v1` | tenant/workflow | workflow | governance |
| `governance.approval.v1` | tenant/workflow | governance | rollout |
| `rollout.commanded.v1` | tenant/change_set | rollout | workers |
| `provider.rotated.v1` | tenant/profile | broker | TLS policy, audit |
| `rollback.commanded.v1` | tenant/change_set | workflow | rollout |
| `evidence.anchored.v1` | tenant/evidence | audit | reporting |
| `telemetry.alert.v1` | tenant/service | observability | workflow |
| `*.dlq.v1` | original key | retry handler | operator review |

### Ordering And Idempotency

- Partition keys are chosen so all events for an asset, workflow, or change set
  are ordered within a partition.
- Every event includes a schema version, command ID, idempotency key, parent
  event hash, and correlation ID.
- Consumers are idempotent and persist processed event IDs.
- Retries use exponential backoff with bounded attempts and DLQ escalation.
- Replay is supported from a workflow checkpoint or event offset.

## Crypto Provider Architecture

```mermaid
flowchart TB
  Caller["Platform Services"] --> Broker["Crypto Provider Broker"]
  Broker --> Registry["Capability Registry"]
  Broker --> Policy["OPA Crypto Policy"]
  Broker --> LibCtxA["OpenSSL libctx: production"]
  Broker --> LibCtxB["OpenSSL libctx: lab"]
  LibCtxA --> FIPSProvider["OpenSSL default/FIPS/base providers"]
  LibCtxA --> PKCSProvider["PKCS#11 provider or engine bridge"]
  LibCtxB --> OQSProvider["oqs-provider"]
  OQSProvider --> LibOQS["liboqs"]
  PKCSProvider --> HSM["HSM or SoftHSM Token"]
  Broker --> Vault["Vault Transit and PKI"]
```

Provider rules:

- No service calls cryptographic primitives directly except the provider broker
  or TLS stack.
- Provider modules are pinned by image digest and binary hash.
- OpenSSL provider activation is explicit per library context.
- Capability discovery is performed at startup and before rollout.
- Runtime provider switching changes a versioned profile, not application code.
- Private keys are non-exportable when backed by PKCS#11 or Vault.
- Plaintext secrets are never persisted and are redacted from logs and traces.
- Secure memory handling and explicit zeroization are required for transient
  buffers that contain secrets.
- FN-DSA is disabled in production until final official FIPS 206 and provider
  conformance are available.

### Algorithm Profiles

| Profile | Intended use | Algorithms |
| --- | --- | --- |
| `classic-baseline` | Existing TLS 1.3 and signing estate | ECDHE, RSA/ECDSA as policy allows |
| `pqc-kem-production` | PQC-ready key establishment | ML-KEM through conformant provider |
| `pqc-signature-production` | Artifact, policy, and certificate signing where supported | ML-DSA or SLH-DSA |
| `hybrid-interoperability` | Controlled TLS migration testing | Provider-supported classical + PQ hybrid groups, no custom TLS extension |
| `research-candidate` | Lab only | FN-DSA candidate or future HQC/BIKE/Classic McEliece capabilities |

## Hybrid TLS Architecture

TLS migration does not alter RFC 8446 behavior. The platform configures and
observes standards-compliant TLS 1.3 stacks. Hybrid behavior is limited to
provider-supported named groups and signature algorithms exposed by OpenSSL or
oqs-provider. Unsupported peers fall back only according to explicit policy.

```mermaid
sequenceDiagram
  participant C as Client
  participant P as TLS Proxy
  participant B as Provider Broker
  participant O as OpenSSL/oqs-provider
  participant A as Audit

  C->>P: TLS 1.3 ClientHello with supported groups
  P->>B: Load active TLS profile
  B->>O: Resolve provider-backed groups and signatures
  O-->>B: Capability set
  B-->>P: Allowed profile
  P->>C: TLS 1.3 negotiation per RFC 8446
  P->>A: Record negotiated version, group, signature, peer cert hash
```

TLS controls:

- TLS 1.3 is mandatory for internal service communication.
- mTLS is required for service-to-service calls.
- Certificate pinning is applied between high-trust services.
- Negotiated TLS metadata is exported to `crypto.observed.v1`.
- Downgrade is a policy violation unless a time-bounded exception exists.
- PQ certificate adoption is staged by ecosystem support and interoperability
  evidence; the platform does not invent certificate semantics.

## GraphRAG Architecture

Neo4j Community Edition stores the property graph for cryptographic inventory,
dependency analysis, trust relationships, blast radius, remediation planning,
and attack surface mapping.

### Graph Model

| Node | Key properties |
| --- | --- |
| `Tenant` | tenant_id, policy_set |
| `Environment` | env_id, criticality, owner |
| `Asset` | asset_id, type, owner, data_lifetime |
| `Endpoint` | host, port, protocol, exposure |
| `Service` | service_id, namespace, workload |
| `Certificate` | fingerprint, issuer, subject, expiry, signature_algorithm |
| `Key` | key_id, algorithm, provider, exportable, owner |
| `Algorithm` | name, standard, security_category, status |
| `Provider` | provider_id, version, hash, capabilities |
| `Finding` | finding_id, severity, evidence |
| `Plan` | plan_id, risk, status |
| `ChangeSet` | change_set_id, version, rollback_ref |
| `Approval` | approval_id, actor, policy_hash |
| `Evidence` | uri, hash, signature |

Relationship examples:

- `(Service)-[:EXPOSES]->(Endpoint)`
- `(Endpoint)-[:NEGOTIATED]->(Algorithm)`
- `(Certificate)-[:USES_SIGNATURE]->(Algorithm)`
- `(Service)-[:DEPENDS_ON]->(Service)`
- `(Service)-[:TRUSTS]->(Certificate)`
- `(Key)-[:BACKED_BY]->(Provider)`
- `(Plan)-[:REMEDIATES]->(Finding)`
- `(ChangeSet)-[:HAS_ROLLBACK]->(ChangeSet)`

GraphRAG rules:

- Retrieval uses parameterized Cypher templates only.
- Graph facts include provenance and confidence.
- Agent prompts receive graph slices, not direct database credentials.
- High-impact graph mutations require source evidence and policy validation.
- Blast-radius queries include transitive dependencies, trust chains, exposed
  endpoints, data lifetime, and owner criticality.

## Governance Architecture

OPA/Rego is the policy decision point. The governance service is the approval
system of record. Policy bundles are signed and versioned.

Governance checkpoints:

| Checkpoint | Trigger | Required decision |
| --- | --- | --- |
| Discovery scope | New scanner target | Asset owner or delegated operator approval |
| Risk classification | New finding | Policy severity and owner assignment |
| Migration plan | Proposed change set | Security architect approval |
| Provider switch | Active provider profile change | Crypto officer approval |
| Key generation | New key or CA material | Key custodian approval |
| Certificate issuance | New internal cert profile | PKI owner approval |
| Production rollout | Canary to production | Service owner and security approval |
| Exception | Weak algorithm retained | Time-bound risk acceptance |
| Rollback | Compensating change | Incident commander or automated policy |

## Deterministic Execution Boundaries

The deterministic boundary is the point where a validated plan becomes a
state-machine command.

Rules:

- Agent reasoning can propose actions but cannot mutate infrastructure.
- A plan becomes executable only after schema validation, policy evaluation,
  dependency analysis, approval, and checkpoint persistence.
- Commands are pure data: desired state, target, preconditions, timeout,
  rollback action, evidence requirements.
- Side effects are performed by workers and recorded as events.
- Replay uses the persisted command stream, not a re-prompted agent answer.

## Distributed State Machine Semantics

```mermaid
stateDiagram-v2
  [*] --> Discovered
  Discovered --> Classified: risk scored
  Classified --> Planned: plan generated
  Planned --> AwaitingApproval: policy requires HITL
  AwaitingApproval --> Approved: signed approval
  AwaitingApproval --> Rejected: rejected or expired
  Approved --> Staged: change set rendered
  Staged --> Canary: limited rollout
  Canary --> Validating: probes and interop checks
  Validating --> Promoting: success threshold met
  Promoting --> Completed: full rollout complete
  Validating --> RollbackPending: validation failure
  Canary --> RollbackPending: error budget breached
  Promoting --> RollbackPending: regression detected
  RollbackPending --> RollingBack: rollback approved or auto-policy
  RollingBack --> RolledBack: compensating actions complete
  Completed --> Monitoring: post-change observation
  Monitoring --> RollbackPending: delayed regression
  Rejected --> [*]
  RolledBack --> [*]
  Monitoring --> [*]
```

State-machine invariants:

- Each transition has exactly one actor: human, policy, or service account.
- Every transition writes an immutable event.
- Invalid transitions are rejected before any side effect.
- Each mutating transition has a compensating transition or explicit
  non-reversible risk record.
- Checkpoints include state hash, input event offsets, policy bundle hash, tool
  versions, provider hashes, and approval artifact IDs.

## Sequence Flows

### Discovery To CBOM And Graph

```mermaid
sequenceDiagram
  participant O as Operator
  participant API as API Gateway
  participant WF as Workflow Engine
  participant MCP as MCP Gateway
  participant Scan as Discovery MCP
  participant CBOM as CBOM Service
  participant G as Neo4j
  participant K as Kafka

  O->>API: Create discovery scope
  API->>WF: Start discovery workflow
  WF->>MCP: Execute inventory tool
  MCP->>Scan: Scan endpoints and artifacts
  Scan-->>MCP: Structured observations
  MCP-->>WF: Evidence references
  WF->>CBOM: Build cryptographic bill of materials
  CBOM->>G: Upsert assets, algorithms, trust edges
  WF->>K: asset.discovered.v1 and cbom.created.v1
```

### Migration Plan With HITL

```mermaid
sequenceDiagram
  participant WF as Workflow
  participant Sup as Supervisor
  participant Graph as GraphRAG
  participant OPA as OPA
  participant Gov as Governance
  participant Human as Approver
  participant Audit as Audit

  WF->>Sup: Request migration plan
  Sup->>Graph: Retrieve blast radius and trust paths
  Graph-->>Sup: Graph slice with provenance
  Sup-->>WF: Typed plan proposal
  WF->>OPA: Evaluate plan
  OPA-->>WF: Allow with approval requirement
  WF->>Gov: Create approval checkpoint
  Gov->>Human: Request decision
  Human-->>Gov: Signed approval
  Gov->>Audit: Anchor approval evidence
  Gov-->>WF: approval artifact ID
```

### Provider Profile Rollout

```mermaid
sequenceDiagram
  participant WF as Workflow
  participant Rollout as Rollout Controller
  participant Broker as Provider Broker
  participant K8s as Kubernetes
  participant Proxy as TLS Proxy
  participant Obs as Observability

  WF->>Rollout: Apply approved change set
  Rollout->>Broker: Verify provider capability and hashes
  Broker-->>Rollout: Capability proof
  Rollout->>K8s: Apply Helm values for canary
  K8s-->>Rollout: Deployment ready
  Rollout->>Proxy: Activate canary TLS profile
  Proxy->>Obs: Emit handshake and error metrics
  Obs-->>WF: Validation result
  WF->>Rollout: Promote or rollback
```

### Rollback

```mermaid
sequenceDiagram
  participant Obs as Observability
  participant WF as Workflow
  participant Gov as Governance
  participant Rollout as Rollout
  participant K8s as Kubernetes
  participant Audit as Audit

  Obs->>WF: Error budget breach
  WF->>Gov: Evaluate rollback policy
  Gov-->>WF: Auto-approved or HITL required
  WF->>Rollout: Execute rollback change set
  Rollout->>K8s: Restore previous provider and TLS profile
  Rollout-->>WF: Rollback evidence
  WF->>Audit: Anchor rollback event
```

## Observability Architecture

```mermaid
flowchart LR
  Services["Platform Services"] --> SDK["OTel SDKs"]
  SDK --> Collector["OpenTelemetry Collector"]
  Collector --> Metrics["Prometheus"]
  Collector --> Logs["Loki"]
  Collector --> Traces["Tempo or Jaeger"]
  Metrics --> Grafana["Grafana Dashboards"]
  Logs --> Grafana
  Traces --> Grafana
```

Required signals:

- API latency, error rate, authz deny rate, idempotency conflicts.
- Workflow transition latency, checkpoint age, replay success, rollback count.
- MCP tool duration, timeout rate, policy denial rate, evidence hash failures.
- Provider load status, capability drift, failed operations, key generation
  count, token availability.
- TLS handshake group, signature algorithm, protocol version, fallback count,
  downgrade violations.
- Kafka lag, DLQ depth, retry count, schema failures.
- Neo4j query latency, constraint violations, graph ingestion lag.
- PostgreSQL transaction latency, lock waits, backup age.
- Vault seal status, token renewal failures, PKI issuance count.

Telemetry rules:

- Every span includes `correlation_id`, `workflow_id`, `tenant_id`, and
  `service.name`.
- Secret values, private key identifiers that reveal sensitive mapping, and
  plaintext payloads are redacted.
- Alerts can open workflow incidents and trigger policy-controlled rollback.

## Rollback Architecture

Rollback is a first-class workflow, not a best-effort script.

Rollback artifacts:

- Previous Helm values and Kubernetes manifests.
- Previous provider profile and provider hashes.
- Previous TLS policy profile.
- Previous certificate chain and trust bundle references.
- Database schema migration rollback plan, if any.
- Event offsets and workflow checkpoints.
- Validation probes and expected success criteria.

Rollback semantics:

- Rollback never deletes audit evidence.
- Rollback restores prior desired state or applies compensating state.
- Key destruction is never automatic; keys are disabled or quarantined first.
- Certificates are revoked only when policy requires it and replacement is
  validated.
- Rollback completion requires health, readiness, TLS, provider, and business
  probes.

## Disaster Recovery Architecture

| Component | Backup | Restore target |
| --- | --- | --- |
| PostgreSQL | WAL archive and periodic base backup to MinIO | RPO 15 minutes, RTO 2 hours |
| Neo4j Community | scheduled dumps plus transaction-safe exports | RPO 4 hours, RTO 4 hours |
| Kafka | topic retention, mirrored backup, exported offsets | RPO 15 minutes, RTO 4 hours |
| MinIO | versioning, object lock, erasure coding, replicated offline copy | RPO 1 hour, RTO 4 hours |
| Vault | encrypted snapshots, unseal/recovery ceremony | RPO 1 hour, RTO 4 hours |
| Helm/GitOps | signed bundle archive | RPO 0 for released bundles |
| Provider binaries | signed OCI images and checksums | RPO 0 for released bundles |

DR runbook:

1. Establish clean Kubernetes cluster from signed manifests.
2. Restore Vault and verify seal/unseal ceremony.
3. Restore PostgreSQL and validate workflow state hashes.
4. Restore MinIO evidence and object-lock status.
5. Restore Neo4j and run graph constraint validation.
6. Restore Kafka topics or import retained event snapshots.
7. Reconcile workflow checkpoints against event offsets.
8. Run provider capability verification and TLS smoke tests.
9. Resume workflows from safe checkpoints.

## Air-Gapped Deployment Architecture

Air-gapped deployments use a signed release bundle:

- OCI images for all services.
- Helm charts and values.
- Python wheelhouse and npm package cache.
- OpenSSL, liboqs, oqs-provider, and SoftHSM build artifacts or pinned source
  archives.
- OPA policy bundles.
- Neo4j schema migrations.
- PostgreSQL migrations.
- Grafana dashboards and alert rules.
- SBOM and CBOM for every artifact.
- Cosign or equivalent signatures and offline verification instructions.

```mermaid
flowchart LR
  Build["Connected Build Zone"] --> Sign["Sign Release Bundle"]
  Sign --> Media["Controlled Transfer Media"]
  Media --> Quarantine["Air-gap Quarantine Scan"]
  Quarantine --> Verify["Offline Signature and SBOM/CBOM Verify"]
  Verify --> Registry["Local OCI and Package Mirrors"]
  Registry --> Cluster["Air-gapped Kubernetes Cluster"]
```

## Deployment Topology

### Local Docker Compose

Used for developer and lab validation:

- API, frontend, worker, MCP gateway.
- PostgreSQL, Neo4j Community, Redis, Kafka-compatible broker or Kafka.
- MinIO, OPA, Vault dev/test mode, SoftHSM.
- OTel Collector, Prometheus, Grafana, Loki.
- Mounted provider bundle for OpenSSL/liboqs/oqs-provider testing.

### Kubernetes And Helm

Production uses Helm charts with:

- Per-namespace RBAC.
- NetworkPolicies denying default egress.
- Pod security standards, seccomp, non-root containers.
- Readiness, liveness, and startup probes.
- Resource requests and limits.
- PodDisruptionBudgets for stateful services.
- Rolling updates with canary support.
- Backup CronJobs and restore Jobs.
- mTLS certificates provisioned from Vault PKI or local CA.

## Operational Model

### Day 0

- Generate offline root and intermediate CA material.
- Establish release signing keys and import trust anchors.
- Build and sign the air-gap bundle.
- Initialize Kubernetes namespaces, RBAC, network policies, and storage.
- Install PostgreSQL, Kafka, Redis, Neo4j, MinIO, Vault, and observability.
- Load policy bundles, graph constraints, event schemas, and provider registry.

### Day 1

- Enroll service identities and mTLS certificates.
- Run provider capability self-tests.
- Run discovery against non-production scopes.
- Generate initial CBOM and graph.
- Configure dashboards and alert routes.
- Validate backup and restore workflows.

### Day 2

- Run scheduled discovery and drift detection.
- Review risk-ranked migration plans.
- Promote approved crypto profiles through canary, staged, and production.
- Monitor TLS negotiation, provider drift, and downgrade exceptions.
- Exercise rollback and DR on a fixed cadence.
- Rotate certificates and service credentials before expiry.

## Implementation Roadmap

| Phase | Goal | Exit criteria |
| --- | --- | --- |
| 0 | Foundation | Repo structure, FastAPI skeleton, Pydantic schemas, OTel baseline, local Compose |
| 1 | Evidence and inventory | Discovery MCPs, CBOM service, PostgreSQL, MinIO evidence, Kafka events |
| 2 | GraphRAG | Neo4j schema, graph ingest, blast-radius queries, graph-backed planning context |
| 3 | Governance | OPA/Rego bundles, approval workflows, immutable audit trail, HITL checkpoints |
| 4 | Crypto broker | OpenSSL provider registry, Vault/SoftHSM integration, provider capability tests |
| 5 | TLS migration | TLS proxy profiles, handshake evidence, downgrade detection, canary rollout |
| 6 | Agents and orchestration | LangGraph supervisor, worker topology, replay, rollback state machine |
| 7 | Production hardening | Helm, network policies, backups, DR, chaos tests, interoperability tests |
| 8 | Air-gap release | signed bundles, local mirrors, offline install, import quarantine |
| 9 | Standards expansion | final FIPS 206 enablement when official artifact and provider support are available |

## Official References

- NIST FIPS 203: https://csrc.nist.gov/pubs/fips/203/final
- NIST FIPS 204: https://csrc.nist.gov/pubs/fips/204/final
- NIST FIPS 205: https://csrc.nist.gov/pubs/fips/205/final
- NIST PQC project and FIPS 206/FN-DSA status material: https://csrc.nist.gov/Projects/post-quantum-cryptography
- RFC 8446 TLS 1.3: https://www.rfc-editor.org/rfc/rfc8446
- OpenSSL provider documentation: https://docs.openssl.org/3.3/man7/provider/
- Open Quantum Safe TLS documentation: https://openquantumsafe.org/applications/tls.html
- MCP transports specification: https://modelcontextprotocol.io/specification/draft/basic/transports
- LangGraph persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- LangGraph human-in-the-loop: https://docs.langchain.com/oss/python/langgraph/human-in-the-loop
- Neo4j Cypher manual: https://neo4j.com/docs/cypher-manual/current/
- OPA policy language: https://www.openpolicyagent.org/docs/policy-language
- OASIS PKCS#11 v3.1: https://docs.oasis-open.org/pkcs11/pkcs11-spec/v3.1/pkcs11-spec-v3.1.html
- Kubernetes architecture: https://kubernetes.io/docs/concepts/architecture/
- Apache Kafka design: https://kafka.apache.org/41/design/design/
- Redis Streams: https://redis.io/docs/latest/develop/data-types/streams/
- OpenTelemetry semantic conventions: https://opentelemetry.io/docs/specs/semconv/
- Vault transit engine: https://developer.hashicorp.com/vault/docs/secrets/transit
- MinIO object locking: https://min.io/docs/minio/linux/administration/object-management/object-retention.html

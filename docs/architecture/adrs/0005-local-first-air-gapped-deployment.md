# ADR 0005: Local-First And Air-Gapped Deployment

## Status

Accepted

## Context

The platform must deploy without required cloud providers and must support
air-gapped environments.

## Decision

Use Docker Compose for local development and lab validation. Use Kubernetes and
Helm for production. Release artifacts are distributed as signed air-gap bundles
containing images, charts, policy bundles, package mirrors, provider artifacts,
database migrations, dashboards, SBOMs, CBOMs, and signatures.

## Consequences

- No managed cloud service is required.
- Dependency download is not allowed at install time in air-gapped mode.
- Every deployable artifact must be pinned, signed, and verifiable offline.
- Operational runbooks must include restore, rollback, and key recovery
  ceremonies.


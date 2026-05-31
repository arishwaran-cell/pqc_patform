# ADR 0006: Zero-Trust Governance And Approval Gates

## Status

Accepted

## Context

Post-quantum migration changes keys, certificates, providers, TLS behavior, and
service trust relationships. Unauthorized or poorly validated changes can break
availability or reduce security.

## Decision

Adopt zero-trust service communication and mandatory governance checkpoints for
production-impacting actions. OPA/Rego is the policy decision point, and the
governance service is the approval system of record.

Mandatory human approval applies to production rollout, provider profile
changes, key generation, certificate issuance, cryptographic exceptions, and
destructive rollback.

## Consequences

- mTLS and RBAC are required everywhere.
- Approval artifacts are signed and stored in immutable evidence.
- Policy exceptions must be scoped, justified, time-bound, and auditable.
- Automated rollback can be pre-approved by policy for well-defined failure
  modes.


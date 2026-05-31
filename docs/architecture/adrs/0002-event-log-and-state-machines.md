# ADR 0002: Kafka Event Log And Deterministic State Machines

## Status

Accepted

## Context

Crypto migration workflows must support deterministic replay, auditability,
rollback, retries, dead-letter queues, ordering guarantees, and correlation IDs.

## Decision

Use Kafka as the primary event log for enterprise deployments. Use Redis for
leases, cache, rate limits, and local coordination. Redis Streams are allowed as
a constrained single-node or edge fallback.

All critical workflows are modeled as deterministic state machines. Events are
partitioned by workflow, asset, or change-set key so related events retain
partition-level ordering.

## Consequences

- Consumers must be idempotent and persist processed event IDs.
- Every event carries schema version, idempotency key, correlation ID, actor,
  parent event hash, and policy bundle hash.
- Replay uses checkpoints and event offsets rather than re-running agent prompts.
- DLQ handling is an operational first-class path, not an afterthought.


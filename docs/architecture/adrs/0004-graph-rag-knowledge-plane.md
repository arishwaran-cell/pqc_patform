# ADR 0004: Neo4j GraphRAG Knowledge Plane

## Status

Accepted

## Context

The platform must support dependency graphs, trust relationships, blast-radius
analysis, remediation planning, and attack-surface mapping.

## Decision

Use Neo4j Community Edition as the graph database. Use PostgreSQL for workflow,
approval, and relational state. Use MinIO for immutable evidence artifacts.

GraphRAG retrieval uses parameterized Cypher templates over a constrained graph
schema. Retrieved graph facts are treated as untrusted context until validated
by workflow rules and policy.

## Consequences

- Graph facts must include provenance and confidence.
- Neo4j writes must be transactional and constraint-backed.
- High-impact graph mutations require evidence references.
- GraphRAG improves planning but does not own execution authority.


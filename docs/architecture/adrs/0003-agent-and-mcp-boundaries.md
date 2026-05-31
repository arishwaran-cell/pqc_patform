# ADR 0003: Agent And MCP Execution Boundaries

## Status

Accepted

## Context

The platform uses LangGraph agents and MCP tools. The required boundary is:
MCP tools execute. Agents reason.

## Decision

Agents can propose structured plans, classify findings, query GraphRAG context,
and recommend remediation. They cannot directly mutate infrastructure or
perform privileged operations.

MCP tools are exposed through an MCP gateway that enforces:

- Typed schemas.
- Per-tool capability allowlists.
- RBAC and OPA checks.
- Human approval preconditions.
- Timeout and cancellation behavior.
- Structured evidence outputs.
- OpenTelemetry traces.

## Consequences

- Prompt injection cannot directly become infrastructure mutation.
- Tool execution is auditable and replayable.
- Stdio tools are used for local single-tenant execution.
- SSE compatibility is supported where required by protocol version, with
  streamable HTTP enabled only when the official SDK/client version supports it.


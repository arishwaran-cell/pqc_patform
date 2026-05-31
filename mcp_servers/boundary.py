from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class TransportKind(StrEnum):
    STDIO = "stdio"
    SSE = "sse"
    STREAMABLE_HTTP = "streamable-http"


class ToolExecutionRequest(BaseModel):
    model_config = ConfigDict(frozen=True)

    tool_name: str
    tenant_id: str
    workflow_id: str
    correlation_id: str
    actor: str
    policy_bundle_hash: str
    approval_artifact_id: str | None = None


class ToolExecutionResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    tool_name: str
    success: bool
    evidence_uri: str
    evidence_sha256: str
    retryable: bool = False

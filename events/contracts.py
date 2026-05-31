from datetime import UTC, datetime
from typing import Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field

EventName = Literal[
    "asset.discovered.v1",
    "crypto.observed.v1",
    "cbom.created.v1",
    "policy.evaluated.v1",
    "migration.plan.proposed.v1",
    "governance.approval.v1",
    "rollout.commanded.v1",
    "provider.rotated.v1",
    "rollback.commanded.v1",
    "evidence.anchored.v1",
]


class EventEnvelope[T: BaseModel](BaseModel):
    model_config = ConfigDict(frozen=True)

    event_id: UUID = Field(default_factory=uuid4)
    event_name: EventName
    schema_version: int = 1
    tenant_id: str
    correlation_id: str
    idempotency_key: str
    actor: str
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    parent_event_hash: str | None = None
    policy_bundle_hash: str | None = None
    payload: T


class AssetDiscoveredPayload(BaseModel):
    asset_id: str
    environment: str
    source: str
    evidence_uri: str
    evidence_sha256: str

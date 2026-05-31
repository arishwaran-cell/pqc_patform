from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class MigrationState(StrEnum):
    DISCOVERED = "discovered"
    CLASSIFIED = "classified"
    PLANNED = "planned"
    AWAITING_APPROVAL = "awaiting-approval"
    APPROVED = "approved"
    STAGED = "staged"
    CANARY = "canary"
    VALIDATING = "validating"
    PROMOTING = "promoting"
    COMPLETED = "completed"
    ROLLBACK_PENDING = "rollback-pending"
    ROLLING_BACK = "rolling-back"
    ROLLED_BACK = "rolled-back"
    REJECTED = "rejected"


ALLOWED_TRANSITIONS: dict[MigrationState, frozenset[MigrationState]] = {
    MigrationState.DISCOVERED: frozenset({MigrationState.CLASSIFIED}),
    MigrationState.CLASSIFIED: frozenset({MigrationState.PLANNED}),
    MigrationState.PLANNED: frozenset({MigrationState.AWAITING_APPROVAL}),
    MigrationState.AWAITING_APPROVAL: frozenset({MigrationState.APPROVED, MigrationState.REJECTED}),
    MigrationState.APPROVED: frozenset({MigrationState.STAGED}),
    MigrationState.STAGED: frozenset({MigrationState.CANARY}),
    MigrationState.CANARY: frozenset({MigrationState.VALIDATING, MigrationState.ROLLBACK_PENDING}),
    MigrationState.VALIDATING: frozenset(
        {MigrationState.PROMOTING, MigrationState.ROLLBACK_PENDING}
    ),
    MigrationState.PROMOTING: frozenset(
        {MigrationState.COMPLETED, MigrationState.ROLLBACK_PENDING}
    ),
    MigrationState.COMPLETED: frozenset({MigrationState.ROLLBACK_PENDING}),
    MigrationState.ROLLBACK_PENDING: frozenset({MigrationState.ROLLING_BACK}),
    MigrationState.ROLLING_BACK: frozenset({MigrationState.ROLLED_BACK}),
    MigrationState.ROLLED_BACK: frozenset(),
    MigrationState.REJECTED: frozenset(),
}


class WorkflowCheckpoint(BaseModel):
    model_config = ConfigDict(frozen=True)

    workflow_id: str
    state: MigrationState
    state_hash: str
    event_offset: int
    policy_bundle_hash: str
    approval_artifact_id: str | None = None


def assert_transition(current: MigrationState, target: MigrationState) -> None:
    if target not in ALLOWED_TRANSITIONS[current]:
        raise ValueError(f"invalid migration transition: {current} -> {target}")

from datetime import UTC, datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class CryptoUseKind(StrEnum):
    TLS_KEY_EXCHANGE = "tls-key-exchange"
    TLS_SIGNATURE = "tls-signature"
    DATA_ENCRYPTION = "data-encryption"
    ARTIFACT_SIGNATURE = "artifact-signature"
    CERTIFICATE_SIGNATURE = "certificate-signature"


class CBOMFinding(BaseModel):
    model_config = ConfigDict(frozen=True)

    finding_id: str
    severity: str
    title: str
    evidence_uri: str


class CryptoUse(BaseModel):
    model_config = ConfigDict(frozen=True)

    asset_id: str
    kind: CryptoUseKind
    algorithm: str
    provider: str | None = None
    certificate_fingerprint: str | None = None
    evidence_uri: str


class CBOMDocument(BaseModel):
    model_config = ConfigDict(frozen=True)

    cbom_id: str
    tenant_id: str
    generated_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    crypto_uses: tuple[CryptoUse, ...]
    findings: tuple[CBOMFinding, ...] = Field(default_factory=tuple)

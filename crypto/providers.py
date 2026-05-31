from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class ProviderKind(StrEnum):
    OPENSSL = "openssl"
    OQS_PROVIDER = "oqs-provider"
    PKCS11 = "pkcs11"
    VAULT_TRANSIT = "vault-transit"
    SOFTHSM = "softhsm"


class AlgorithmStatus(StrEnum):
    APPROVED = "approved"
    STANDARDS_GATED = "standards-gated"
    LAB_ONLY = "lab-only"
    DISABLED = "disabled"


class CryptoCapability(BaseModel):
    model_config = ConfigDict(frozen=True)

    algorithm: str
    standard: str
    provider_kind: ProviderKind
    provider_name: str
    provider_version: str
    provider_sha256: str
    status: AlgorithmStatus
    supports_keygen: bool
    supports_sign: bool = False
    supports_verify: bool = False
    supports_kem: bool = False


class ProviderProfile(BaseModel):
    model_config = ConfigDict(frozen=True)

    profile_id: str
    description: str
    capabilities: tuple[CryptoCapability, ...] = Field(default_factory=tuple)
    policy_bundle_hash: str

    def require_algorithm(self, algorithm: str) -> CryptoCapability:
        for capability in self.capabilities:
            if capability.algorithm == algorithm and capability.status == AlgorithmStatus.APPROVED:
                return capability
        raise ValueError(f"algorithm is not approved in provider profile: {algorithm}")

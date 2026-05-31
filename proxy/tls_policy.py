from pydantic import BaseModel, ConfigDict


class TLSPolicyProfile(BaseModel):
    model_config = ConfigDict(frozen=True)

    profile_id: str
    min_tls_version: str = "TLSv1.3"
    require_client_certificate: bool = True
    allowed_groups: tuple[str, ...]
    allowed_signature_algorithms: tuple[str, ...]
    fallback_allowed: bool = False
    policy_bundle_hash: str

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="PQC_",
        extra="ignore",
        case_sensitive=False,
    )

    environment: Literal["local", "test", "staging", "production"] = "local"
    service_name: str = "pqc-api"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    enable_openapi_docs: bool = True

    postgres_dsn: SecretStr = Field(
        default=SecretStr("postgresql://pqc:pqc-local-change-me@postgres:5432/pqc")
    )
    redis_url: str = "redis://redis:6379/0"
    kafka_bootstrap_servers: str = "kafka:9092"
    neo4j_uri: str = "bolt://neo4j:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: SecretStr = Field(default=SecretStr("neo4j-local-change-me"))
    minio_endpoint: str = "http://minio:9000"
    vault_addr: str = "http://vault:8200"
    otlp_endpoint: str = "http://otel-collector:4317"

    mtls_ca_file: str = "/run/secrets/pqc_ca.crt"
    mtls_cert_file: str = "/run/secrets/pqc_api.crt"
    mtls_key_file: str = "/run/secrets/pqc_api.key"


@lru_cache
def get_settings() -> Settings:
    return Settings()

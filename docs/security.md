# Security Model

## Service Identity

Each service receives:

- A Kubernetes ServiceAccount with minimum required permissions.
- A local CA-signed mTLS certificate.
- A policy identity mapped to OPA/Rego input.
- Distinct credentials per namespace and service boundary.

## Secrets

Secrets are generated outside source control and stored under `.secrets/` only
for local development. Kubernetes secrets are created from an offline ceremony or
from Vault once Vault is initialized and unsealed.

Never commit plaintext credentials, root tokens, unseal keys, private keys, or
provider signing keys.

## mTLS

The repository includes a local CA bootstrap for development. Production must
use an offline root CA, intermediate service CA, pinned trust bundles, and
rotation procedures.

## Policy

OPA/Rego policy in `policies/rego` gates crypto changes, provider profile
updates, key generation, and production rollouts.

